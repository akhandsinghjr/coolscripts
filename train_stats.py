import requests
from datetime import datetime, timedelta

train_no = input("Enter Train Number: ").strip()
date = input("Enter Date (YYYY-MM-DD): ").strip()
station = input("Enter Station Code: ").strip().upper()
till_year = int(input("Enter Till Year (e.g., 2020): ").strip())
iteration = int(input("Enter Iteration Count (e.g., 100): ").strip())

headers = {
    "accept": "*/*",
    "accept-language": "en-US,en;q=0.8",
    "content-type": "application/json",
    "sec-ch-ua": "\"Brave\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\"",
    "sec-ch-ua-mobile": "?1",
    "sec-ch-ua-platform": "\"Android\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "sec-gpc": "1",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

arrival_times = []
date_obj = datetime.strptime(date, "%Y-%m-%d")

print(f"\nFetching data for train {train_no} at station {station}...\n")

for i in range(iteration):
    current_date = date_obj - timedelta(days=i*7)
    date_str = current_date.strftime("%Y-%m-%d")
    if current_date.year < till_year:
        break
    
    url = f"https://railradar.in/api/v1/trains/{train_no}?journeyDate={date_str}&dataType=live&dataProvider=railradar"
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            
            if "data" in data and "route" in data["data"]:
                for stop in data["data"]["route"]:
                    if stop.get("stationCode") == station:
                        arrival_timestamp = stop.get("actualArrival")
                        if arrival_timestamp:
                            arrival_dt = datetime.fromtimestamp(arrival_timestamp)
                            arrival_time = arrival_dt.strftime("%H:%M")
                            arrival_times.append(arrival_time)
                            print(f"{date_str}: {arrival_time} ({arrival_dt.strftime('%Y-%m-%d %H:%M:%S')})")
                        break
        
    except Exception as e:
        print(f"Error fetching data for {date_str}: {e}")
        break;

# Calculate statistics
if arrival_times:
    print(f"\n{'='*50}")
    print(f"Statistics for train {train_no} at station {station}")
    print(f"{'='*50}")
    print(f"Total data points: {len(arrival_times)}\n")
    
    # Parse times and calculate average
    total_minutes = 0
    valid_count = 0
    for time_str in arrival_times:
        try:
            time_obj = datetime.strptime(time_str, "%H:%M")
            total_minutes += time_obj.hour * 60 + time_obj.minute
            valid_count += 1
        except:
            pass
    
    if valid_count > 0:
        average_minutes = total_minutes // valid_count
        average_hour = average_minutes // 60
        average_minute = average_minutes % 60
        average_time = f"{average_hour:02d}:{average_minute:02d}"
        print(f"Average Arrival Time: {average_time}")
    
    earliest_time = min(arrival_times)
    latest_time = max(arrival_times)
    
    print(f"Earliest Arrival: {earliest_time}")
    print(f"Latest Arrival: {latest_time}")
else:
    print(f"\nNo arrival data found for train {train_no} at station {station}")
