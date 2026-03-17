#!/usr/bin/env python3
import os
import datetime
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),  # Logs to console (visible in Render logs)
        logging.FileHandler('/tmp/health_check.log')  # Optional: save to file
    ]
)

def main():
    """Main health check function"""
    logging.info("=" * 50)
    logging.info("Health Check Started")
    
    # Gather service information
    service_name = os.environ.get('RENDER_SERVICE_NAME', 'Unknown')
    service_id = os.environ.get('RENDER_SERVICE_ID', 'Unknown')
    timestamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
    
    logging.info(f"Service Name: {service_name}")
    logging.info(f"Service ID: {service_id}")
    logging.info(f"Timestamp (UTC): {timestamp}")
    
    # Check if this is a cold start (service waking from sleep)
    is_cold_start = os.environ.get('RENDER_COLD_START', 'false') == 'true'
    logging.info(f"Cold Start: {'Yes' if is_cold_start else 'No'}")
    
    # Simulate a health check (you could add real checks here)
    logging.info("Health Status: OK")
    logging.info("=" * 50)
    
    return 0

if __name__ == '__main__':
    exit(main())