#Synthetic Traffic Incident Dataset Generator
import random
from datetime import datetime, timedelta
import pandas as pd
from dataset_config import (
    RANDOM_SEED,
    DEFAULT_NUM_RECORDS,
    START_DATE,
    END_DATE,
    CITIES,
    LOCATIONS,
    LOW_CONGESTION,
    MEDIUM_CONGESTION,
    HIGH_CONGESTION,
    SEVERE_CONGESTION,
    SOURCE_TYPES,
    SOURCE_WEIGHTS,
    INCIDENT_TYPES,
    TIME_WINDOWS,
    VEHICLE_COUNT_RULES,
    LANES_BLOCKED_RULES,
    SEVERITY_RULES,
    CONGESTION_RULES,
    SUGGESTED_ACTION_RULES,
    COMPLAINT_TEMPLATES,
    SUMMARY_TEMPLATES,
)
random.seed(RANDOM_SEED)
def generate_timestamp():
    """
    Generate a realistic timestamp between START_DATE and END_DATE.
    The time is selected from predefined traffic windows.
    """

    start_date = datetime.strptime(START_DATE, "%Y-%m-%d")
    end_date = datetime.strptime(END_DATE, "%Y-%m-%d")

    random_days = random.randint(0, (end_date - start_date).days)
    selected_date = start_date + timedelta(days=random_days)

    time_window = random.choice(list(TIME_WINDOWS.keys()))
    window = TIME_WINDOWS[time_window]

    start_hour, _ = map(int, window["start"].split(":"))
    end_hour, _ = map(int, window["end"].split(":"))

    if time_window == "Night":
        hour = random.choice(list(range(23, 24)) + list(range(0, 6)))
    else:
        hour = random.randint(start_hour, end_hour - 1)

    minute = random.randint(0, 59)

    timestamp = selected_date.replace(
        hour=hour,
        minute=minute,
        second=0,
        microsecond=0,
    )

    return timestamp, time_window


def generate_city_and_location():
    """
    Generate a city, location, and corresponding road type.
    """

    city = random.choice(CITIES)

    location = random.choice(
        list(LOCATIONS[city].keys())
    )

    road_type = LOCATIONS[city][location]

    return city, location, road_type

def generate_source():
    """
    Generate a traffic information source based on predefined probabilities.
    """

    return random.choices(
        SOURCE_TYPES,
        weights=SOURCE_WEIGHTS,
        k=1,
    )[0]


def generate_incident():
    """
    Generate a random traffic incident type.
    """
    return random.choice(INCIDENT_TYPES)

def generate_vehicle_count(road_type, time_window):
    """
    Generate a realistic vehicle count based on road type
    and traffic time window.
    """

    vehicle_range = VEHICLE_COUNT_RULES[road_type]

    min_count = vehicle_range["min"]
    max_count = vehicle_range["max"]

    base_count = random.randint(min_count, max_count)

    multiplier = TIME_WINDOWS[time_window]["traffic_multiplier"]

    vehicle_count = int(base_count * multiplier)

    return vehicle_count


def generate_lanes_blocked(incident):
    #Generate the number of blocked lanes based on the incident type.
    lane_range = LANES_BLOCKED_RULES[incident]

    min_lanes = lane_range["min"]
    max_lanes = lane_range["max"]

    return random.randint(min_lanes, max_lanes)


def generate_severity(incident):
    #Generate the severity level based on the incident type.
    

    severity_distribution = SEVERITY_RULES[incident]

    severity_levels = list(severity_distribution.keys())
    severity_weights = list(severity_distribution.values())

    return random.choices(
        severity_levels,
        weights=severity_weights,
        k=1,
    )[0]


def generate_congestion(vehicle_count, blocked_lanes):
    #Determine congestion level using vehicle count and blocked lanes.
    
    if vehicle_count <= 40 and blocked_lanes == 0:
        return LOW_CONGESTION

    elif vehicle_count <= 80 and blocked_lanes <= 1:
        return MEDIUM_CONGESTION

    elif vehicle_count <= 130 and blocked_lanes <= 2:
        return HIGH_CONGESTION

    return SEVERE_CONGESTION


def generate_suggested_action(incident):
    #Generate a suggested action based on the incident type.

    return SUGGESTED_ACTION_RULES[incident]


def generate_complaint(source, location, incident):
    #Generate a complaint or traffic report.
    template = random.choice(COMPLAINT_TEMPLATES[source])

    return template.format(
        location=location,
        incident=incident,
    )


def generate_summary(incident, location):
    #Generate a short summary.

    template = SUMMARY_TEMPLATES[incident]

    return template.format(
        location=location,
    )


def generate_record(record_id):
    #Generate a single traffic incident record.

    timestamp, time_window = generate_timestamp()

    city, location, road_type = generate_city_and_location()

    source = generate_source()

    incident = generate_incident()

    vehicle_count = generate_vehicle_count(
        road_type,
        time_window,
    )

    blocked_lanes = generate_lanes_blocked(
        incident,
    )

    severity = generate_severity(
        incident,
    )

    congestion = generate_congestion(
        vehicle_count,
        blocked_lanes,
    )

    action = generate_suggested_action(
        incident,
    )

    complaint = generate_complaint(
        source,
        location,
        incident,
    )

    summary = generate_summary(
        incident,
        location,
    )

    record = {
        "incident_id": record_id,
        "timestamp": timestamp,
        "time_window": time_window,
        "city": city,
        "location": location,
        "road_type": road_type,
        "source": source,
        "incident_type": incident,
        "vehicle_count": vehicle_count,
        "blocked_lanes": blocked_lanes,
        "severity": severity,
        "congestion_level": congestion,
        "recommended_action": action,
        "complaint_text": complaint,
        "summary": summary,
    }

    return record


def build_dataset(num_records=DEFAULT_NUM_RECORDS):
    #Build the complete dataset.
    dataset = []

    for record_id in range(1, num_records + 1):
        dataset.append(
            generate_record(record_id)
        )

    return pd.DataFrame(dataset)

def save_dataset():
    
    #Generate and save the dataset.

    dataset = build_dataset()

    output_path = "data/raw/traffic_incidents_dataset.csv"

    dataset.to_csv(
        output_path,
        index=False,
    )

    print("\nDataset generated successfully.")
    print(f"Total Records : {len(dataset)}")
    print(f"Saved To      : {output_path}")

if __name__ == "__main__":
    save_dataset()