#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from agentic_stock_picker.crew import AgenticStockPicker

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    inputs = {
        'sector': 'Technology',
    }

    try:
        result = AgenticStockPicker().crew().kickoff(inputs=inputs)
        print(result.raw)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")



