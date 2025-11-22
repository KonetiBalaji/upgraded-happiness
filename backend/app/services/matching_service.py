"""
Matching Service

This module implements the core matching algorithm that finds potential
matches between seekers (elderly travelers) and helpers based on their
flight PNR information. Matches are scored based on flight overlap,
language compatibility, and journey similarity.
"""

from sqlalchemy.orm import Session
from typing import List, Dict, Tuple
from datetime import datetime, timedelta
from app.models.pnr import PNR
from app.models.match import Match
from app.models.user import User

class MatchingService:
    """
    Service for finding and scoring matches between users based on flight PNRs.
    
    The matching algorithm considers:
    - Exact flight matches (same flight number)
    - Partial matches (same route and date)
    - Multi-leg journey matches
    - Language compatibility between seeker and helper
    """
    
    def __init__(self, db: Session):
        """
        Initialize matching service with database session.
        
        Args:
            db: SQLAlchemy database session
        """
        self.db = db
    
    def find_matches(self, pnr_id: int) -> List[Dict]:
        """
        Find all potential matches for a given PNR.
        
        Searches for other PNRs that overlap with the given PNR's journey,
        considering user roles (seeker/helper) and language compatibility.
        Creates Match records in the database for new matches.
        
        Args:
            pnr_id: ID of the PNR to find matches for
            
        Returns:
            List[Dict]: List of match dictionaries with score, type, and matched legs,
                       sorted by score (highest first)
        """
        # Get the PNR to find matches for
        current_pnr = self.db.query(PNR).filter(PNR.id == pnr_id).first()
        if not current_pnr:
            return []
        
        # Get the user who owns this PNR
        current_user = self.db.query(User).filter(User.id == current_pnr.user_id).first()
        current_user_role = current_user.role
        
        # Determine if current user is seeker or helper
        # 'seeker' = needs help, 'helper' = provides help, 'both' = can do either
        is_seeker = current_user_role in ['seeker', 'both']
        is_helper = current_user_role in ['helper', 'both']
        
        # Get all other PNRs (exclude current user's PNRs)
        other_pnrs = self.db.query(PNR).filter(PNR.user_id != current_pnr.user_id).all()
        
        matches = []
        
        # Check each other PNR for potential matches
        for other_pnr in other_pnrs:
            other_user = self.db.query(User).filter(User.id == other_pnr.user_id).first()
            
            # Language matching: Helper must speak seeker's language
            # This ensures effective communication between matched users
            if is_seeker and other_user.role in ['helper', 'both']:
                if not self._check_language_match(current_user, other_user):
                    continue  # Skip if languages don't match
            elif is_helper and other_user.role in ['seeker', 'both']:
                if not self._check_language_match(other_user, current_user):
                    continue  # Skip if languages don't match
            else:
                continue  # Not a valid seeker-helper pair
            
            # Build journey graphs - get all flights for both users
            # This allows matching on multi-leg journeys
            current_journey = self._build_journey_graph(current_pnr.user_id)
            other_journey = self._build_journey_graph(other_pnr.user_id)
            
            # Calculate match score based on flight overlap
            score, match_type, matched_legs = self._calculate_match_score(
                current_pnr, other_pnr, current_journey, other_journey
            )
            
            if score > 0:  # Only return matches with positive score
                # Check if match already exists (avoid duplicates)
                existing_match = self.db.query(Match).filter(
                    ((Match.seeker_pnr_id == current_pnr.id) & (Match.helper_pnr_id == other_pnr.id)) |
                    ((Match.seeker_pnr_id == other_pnr.id) & (Match.helper_pnr_id == current_pnr.id))
                ).first()
                
                if not existing_match:
                    # Create new match record in database
                    seeker_pnr_id = current_pnr.id if is_seeker else other_pnr.id
                    helper_pnr_id = other_pnr.id if is_seeker else current_pnr.id
                    
                    new_match = Match(
                        seeker_pnr_id=seeker_pnr_id,
                        helper_pnr_id=helper_pnr_id,
                        match_score=score,
                        match_type=match_type,
                        matched_legs=str(matched_legs)
                    )
                    self.db.add(new_match)
                    self.db.commit()
                    matches.append({
                        "match_id": new_match.id,
                        "pnr": other_pnr,
                        "score": score,
                        "type": match_type,
                        "matched_legs": matched_legs
                    })
                else:
                    # Use existing match
                    matches.append({
                        "match_id": existing_match.id,
                        "pnr": other_pnr,
                        "score": score,
                        "type": match_type,
                        "matched_legs": matched_legs
                    })
        
        # Sort by score (highest first) - best matches first
        matches.sort(key=lambda x: x["score"], reverse=True)
        return matches
    
    def _build_journey_graph(self, user_id: int) -> List[Dict]:
        """
        Build a journey graph from all PNRs of a user.
        
        Creates a chronological list of all flight legs for a user,
        which is used for multi-leg journey matching.
        
        Args:
            user_id: ID of the user
            
        Returns:
            List[Dict]: List of flight leg dictionaries sorted by departure date/time
        """
        pnrs = self.db.query(PNR).filter(PNR.user_id == user_id).order_by(
            PNR.departure_date, PNR.departure_time
        ).all()
        
        journey = []
        for pnr in pnrs:
            journey.append({
                "pnr_id": pnr.id,
                "origin": pnr.origin_airport,
                "destination": pnr.destination_airport,
                "date": pnr.departure_date,
                "time": pnr.departure_time,
                "flight_number": pnr.flight_number,
                "airline_code": pnr.airline_code
            })
        
        return journey
    
    def _calculate_match_score(
        self, 
        pnr1: PNR, 
        pnr2: PNR, 
        journey1: List[Dict], 
        journey2: List[Dict]
    ) -> Tuple[int, str, List[Dict]]:
        """
        Calculate match score between two PNRs and their journeys.
        
        Scoring algorithm:
        - Exact PNR match: 100 points
        - Same flight number: +10 points
        - Same route (origin/destination/date): +3 points
        - Same airline: +2 points
        - Time proximity (within 2 hours): +1 point
        - Multi-leg matches: +3 points per matching leg
        
        Args:
            pnr1: First PNR to compare
            pnr2: Second PNR to compare
            journey1: Journey graph for pnr1's user
            journey2: Journey graph for pnr2's user
            
        Returns:
            Tuple[int, str, List[Dict]]: (score, match_type, matched_legs)
                - score: Numerical match score (higher = better match)
                - match_type: 'exact', 'partial', or 'leg'
                - matched_legs: List of matched flight leg information
        """
        score = 0
        matched_legs = []
        match_type = "partial"
        
        # Exact PNR match
        if pnr1.pnr_number == pnr2.pnr_number:
            score += 100
            match_type = "exact"
            matched_legs.append({
                "pnr1_id": pnr1.id,
                "pnr2_id": pnr2.id,
                "type": "exact"
            })
            return score, match_type, matched_legs
        
        # Direct leg match (same origin, destination, date)
        if (pnr1.origin_airport == pnr2.origin_airport and 
            pnr1.destination_airport == pnr2.destination_airport and
            pnr1.departure_date == pnr2.departure_date):
            score += 3
            
            # Same flight number
            if pnr1.flight_number == pnr2.flight_number:
                score += 10
                match_type = "exact"
            
            # Same airline
            if pnr1.airline_code == pnr2.airline_code:
                score += 2
            
            # Time proximity (within 2 hours)
            if pnr1.departure_time and pnr2.departure_time:
                time_diff = abs(
                    (datetime.combine(pnr1.departure_date, pnr1.departure_time) -
                     datetime.combine(pnr2.departure_date, pnr2.departure_time)).total_seconds() / 3600
                )
                if time_diff <= 2:
                    score += 1
            
            matched_legs.append({
                "pnr1_id": pnr1.id,
                "pnr2_id": pnr2.id,
                "origin": pnr1.origin_airport,
                "destination": pnr1.destination_airport,
                "date": str(pnr1.departure_date)
            })
        
        # Multi-leg journey matching
        for leg1 in journey1:
            for leg2 in journey2:
                if (leg1["origin"] == leg2["origin"] and 
                    leg1["destination"] == leg2["destination"] and
                    leg1["date"] == leg2["date"]):
                    leg_score = 3
                    
                    if leg1["flight_number"] == leg2["flight_number"]:
                        leg_score += 10
                    
                    if leg1["airline_code"] == leg2["airline_code"]:
                        leg_score += 2
                    
                    score += leg_score
                    matched_legs.append({
                        "leg1_pnr_id": leg1["pnr_id"],
                        "leg2_pnr_id": leg2["pnr_id"],
                        "origin": leg1["origin"],
                        "destination": leg1["destination"],
                        "date": str(leg1["date"])
                    })
        
        # Determine match type based on coverage
        if len(matched_legs) > 1:
            match_type = "leg"
        elif score >= 10:
            match_type = "exact"
        
        return score, match_type, matched_legs
    
    def _check_language_match(self, seeker: User, helper: User) -> bool:
        """
        Check if helper speaks at least one of the seeker's languages.
        
        This ensures that matched users can communicate effectively.
        If languages are not specified for either user, the match is allowed.
        
        Args:
            seeker: User seeking help
            helper: User providing help
            
        Returns:
            bool: True if languages match or not specified, False otherwise
        """
        seeker_langs = seeker.languages_spoken or []
        helper_langs = helper.languages_spoken or []
        
        if not seeker_langs or not helper_langs:
            return True  # Allow if languages not specified
        
        # Convert to sets for intersection
        seeker_languages = set(seeker_langs) if isinstance(seeker_langs, list) else set()
        helper_languages = set(helper_langs) if isinstance(helper_langs, list) else set()
        
        # Helper must speak at least one of seeker's languages
        return bool(seeker_languages.intersection(helper_languages))

