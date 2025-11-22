import requests
from datetime import datetime, timedelta

def fetch_updates():
    """
    Fetches updates from the e-voting platform.
    
    Returns:
        dict: Contains status and a list of updates with their types and messages.
    """
    # Production API endpoint - replace with your actual endpoint
    url = "https://easevotegh.com/updates/platform"
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        
        try:
            data = response.json()
            if not data or 'updates' not in data:
                raise ValueError("Invalid response format")
            print(f"Successfully fetched updates from {url}")
            return data
        except ValueError:
            print("Warning: Invalid JSON response, falling back to mock data.")
    
    except requests.RequestException as e:
        print(f"Error fetching updates from {url}: {e}")
        print("Using mock data as fallback.")

    # ---- fallback mock data with comprehensive e-voting updates ----
    current_time = datetime.now()
    return {
        "status": "mock",
        "last_updated": current_time.isoformat(),
        "updates": [
            {
                "type": "election",
                "title": "Upcoming National Elections",
                "message": "National elections scheduled for " + (current_time + timedelta(days=30)).strftime("%B %d, %Y") + ". Registration closes 15 days before the election date.",
                "priority": "high",
                "start_date": (current_time + timedelta(days=15)).strftime("%Y-%m-%d"),
                "end_date": (current_time + timedelta(days=45)).strftime("%Y-%m-%d")
            },
            {
                "type": "maintenance",
                "title": "Scheduled System Maintenance",
                "message": "The e-voting platform will be down for maintenance on " + 
                          (current_time + timedelta(days=2)).strftime("%A, %B %d, %Y") + 
                          " from 2:00 AM to 5:00 AM UTC.",
                "start_time": (current_time + timedelta(days=2, hours=2)).isoformat(),
                "end_time": (current_time + timedelta(days=2, hours=5)).isoformat()
            },
            {
                "type": "feature",
                "title": "New Voter Verification Process",
                "message": "We've enhanced our voter verification process with biometric authentication for increased security.",
                "date_implemented": (current_time - timedelta(days=5)).strftime("%Y-%m-%d")
            },
            {
                "type": "candidate",
                "title": "Candidate Registration Open",
                "message": "Candidate registration for local elections is now open. Deadline is " + 
                          (current_time + timedelta(days=10)).strftime("%B %d, %Y") + ".",
                "deadline": (current_time + timedelta(days=10)).strftime("%Y-%m-%d")
            },
            {
                "type": "result",
                "title": "Previous Election Results Published",
                "message": "The results of the recent Student Union elections have been published on the results portal.",
                "election_date": (current_time - timedelta(days=7)).strftime("%Y-%m-%d"),
                "result_url": "/elections/results/student-union-2023"
            }
        ]
    }
