"""
PNR Service

This module provides utilities for validating and parsing PNR
(Passenger Name Record) data. PNRs are booking reference numbers
used by airlines to identify reservations.
"""

import re
from typing import Optional

class PNRService:
    """
    Service for PNR validation and parsing.
    
    Provides static methods for validating PNR format and parsing
    raw PNR data into structured format for database storage.
    """
    
    @staticmethod
    def validate_pnr_format(pnr: str) -> bool:
        """
        Validate PNR format.
        
        Standard PNRs are 6 alphanumeric characters (letters and numbers).
        This method checks if the provided PNR matches this format.
        
        Args:
            pnr: PNR string to validate
            
        Returns:
            bool: True if PNR format is valid, False otherwise
        """
        if not pnr:
            return False
        
        # PNR format: exactly 6 alphanumeric characters (uppercase)
        pattern = r'^[A-Z0-9]{6}$'
        return bool(re.match(pattern, pnr.upper()))
    
    @staticmethod
    def parse_pnr_data(pnr_number: str, raw_data: dict) -> dict:
        """
        Parse raw PNR data into structured format.
        
        Converts raw PNR data (from airline APIs, ticket PDFs, or user input)
        into a standardized dictionary format for database storage.
        
        Note: In production, this would integrate with airline APIs or
        use OCR to parse ticket PDFs/images.
        
        Args:
            pnr_number: The PNR booking reference number
            raw_data: Dictionary containing raw flight information
            
        Returns:
            dict: Structured PNR data dictionary with standardized field names
        """
        # Placeholder for actual parsing logic
        # In production, this would call airline APIs or parse ticket PDFs
        return {
            "pnr_number": pnr_number,
            "airline_code": raw_data.get("airline_code"),
            "flight_number": raw_data.get("flight_number"),
            "origin_airport": raw_data.get("origin"),
            "destination_airport": raw_data.get("destination"),
            "departure_date": raw_data.get("departure_date"),
            "departure_time": raw_data.get("departure_time"),
            "arrival_date": raw_data.get("arrival_date"),
            "arrival_time": raw_data.get("arrival_time"),
            "passenger_name": raw_data.get("passenger_name"),
            "seat_number": raw_data.get("seat_number")
        }

