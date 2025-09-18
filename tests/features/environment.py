"""
Environment file for Behave - Hooks para BDD
"""
from utils.driver_manager import DriverManager

def before_scenario(context, scenario):
    """Hook executado antes de cada cenário"""
    context.driver = DriverManager().get_driver()
    context.created_records = []

def after_scenario(context, scenario):
    """Hook executado após cada cenário"""
    if hasattr(context, 'driver') and context.driver:
        try:
            context.driver.quit()
        except Exception:
            pass
