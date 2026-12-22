RANDOM_SEED = 42
DEFAULT_NUM_RECORDS = 2000
# =====================================================
# DATASET SETTINGS
# =====================================================
START_DATE = "2026-01-01"
END_DATE = "2026-06-30"
#=====================================================
# ROAD TYPE CONSTANTS
# =====================================================
HIGHWAY = "Highway"
ARTERIAL = "Arterial Road"
URBAN = "Urban Road"
RESIDENTIAL = "Residential Road"
# =====================================================
# INCIDENT TYPE CONSTANTS
# =====================================================
ACCIDENT = "Accident"
CONSTRUCTION = "Construction"
HEAVY_TRAFFIC = "Heavy Traffic"
SIGNAL_FAILURE = "Signal Failure"
ROAD_BLOCK = "Road Block"
PUBLIC_EVENT = "Public Event"
# =====================================================
# SOURCE TYPE CONSTANTS
# =====================================================
CITIZEN_COMPLAINT = "Citizen Complaint"
TRAFFIC_NEWS = "Traffic News"
SOCIAL_MEDIA = "Social Media"
# =====================================================
# SEVERITY CONSTANTS
# =====================================================
LOW = "Low"
MEDIUM = "Medium"
HIGH = "High"
CRITICAL = "Critical"
#================================
# CONGESTION CONSTANTS
# =====================================================
LOW_CONGESTION = "Low"
MEDIUM_CONGESTION = "Medium"
HIGH_CONGESTION = "High"
SEVERE_CONGESTION = "Severe"
# =====================================================
# CITIES
# =====================================================

CITIES = [
    "Delhi",
    "Mumbai",
    "Bengaluru",
    "Hyderabad",
    "Chennai",
    "Pune",
    "Kolkata",
    "Ahmedabad",
    "Jaipur",
    "Lucknow",
]
# =====================================================
# LOCATIONS
# =====================================================
LOCATIONS = {
    "Delhi": {
        "Connaught Place": URBAN,
        "ITO": ARTERIAL,
        "AIIMS Flyover": URBAN,
        "Dhaula Kuan": ARTERIAL,
        "Karol Bagh": URBAN,
        "India Gate Circle": URBAN,
        "Ashram Chowk": ARTERIAL,
        "Rajouri Garden": URBAN,
        "Ring Road": ARTERIAL,
        "NH-24": HIGHWAY,
    },

    "Mumbai": {
        "Bandra": URBAN,
        "Andheri": URBAN,
        "Dadar": URBAN,
        "Kurla": URBAN,
        "Powai": URBAN,
        "Marine Drive": URBAN,
        "CST Junction": ARTERIAL,
        "Sion": ARTERIAL,
        "Worli": URBAN,
        "Eastern Express Highway": HIGHWAY,
    },

    "Bengaluru": {
        "Silk Board Junction": URBAN,
        "Electronic City": URBAN,
        "Whitefield": URBAN,
        "Hebbal Flyover": ARTERIAL,
        "MG Road": URBAN,
        "KR Puram": URBAN,
        "Marathahalli": URBAN,
        "Majestic": URBAN,
        "Bellandur": URBAN,
        "Outer Ring Road": ARTERIAL,
    },

    "Hyderabad": {
        "Gachibowli": URBAN,
        "Hitech City": URBAN,
        "Punjagutta": ARTERIAL,
        "Ameerpet": URBAN,
        "Secunderabad": URBAN,
        "Jubilee Hills": URBAN,
        "LB Nagar": ARTERIAL,
        "Madhapur": URBAN,
        "Banjara Hills": URBAN,
        "Tank Bund": ARTERIAL,
    },

    "Chennai": {
        "T Nagar": URBAN,
        "Guindy": URBAN,
        "Anna Salai": ARTERIAL,
        "Velachery": URBAN,
        "OMR": HIGHWAY,
        "Tambaram": URBAN,
        "Koyambedu": URBAN,
        "Adyar": URBAN,
        "Marina Beach Road": ARTERIAL,
        "Egmore": URBAN,
    },

    "Pune": {
        "Hinjawadi": URBAN,
        "Shivajinagar": URBAN,
        "Swargate": ARTERIAL,
        "Kothrud": URBAN,
        "Hadapsar": URBAN,
        "FC Road": URBAN,
        "Baner": URBAN,
        "Wakad": URBAN,
        "Pimpri": URBAN,
        "Pune Station": ARTERIAL,
    },

    "Kolkata": {
        "Esplanade": URBAN,
        "Park Street": URBAN,
        "Howrah Bridge": ARTERIAL,
        "Salt Lake": URBAN,
        "EM Bypass": HIGHWAY,
        "Garia": URBAN,
        "New Town": URBAN,
        "Dum Dum": URBAN,
        "Sealdah": URBAN,
        "Rashbehari": URBAN,
    },

    "Ahmedabad": {
        "SG Highway": HIGHWAY,
        "Ashram Road": ARTERIAL,
        "Satellite": URBAN,
        "Maninagar": URBAN,
        "Naroda": URBAN,
        "Bopal": URBAN,
        "CG Road": URBAN,
        "Kalupur": URBAN,
        "Nehrunagar": URBAN,
        "ISKCON Crossroad": ARTERIAL,
    },

    "Jaipur": {
        "MI Road": URBAN,
        "Tonk Road": ARTERIAL,
        "Vaishali Nagar": URBAN,
        "Malviya Nagar": URBAN,
        "Ajmer Road": HIGHWAY,
        "Bani Park": URBAN,
        "Mansarovar": URBAN,
        "Sindhi Camp": URBAN,
        "Jawahar Circle": URBAN,
        "Civil Lines": URBAN,
    },

    "Lucknow": {
        "Hazratganj": URBAN,
        "Gomti Nagar": URBAN,
        "Charbagh": URBAN,
        "Alambagh": URBAN,
        "Indira Nagar": URBAN,
        "Shaheed Path": HIGHWAY,
        "Polytechnic Crossing": ARTERIAL,
        "Aminabad": URBAN,
        "Kaiserbagh": URBAN,
        "Faizabad Road": ARTERIAL,
    },
}
# =====================================================
# INCIDENT TYPES
# =====================================================
INCIDENT_TYPES = [
    ACCIDENT,
    CONSTRUCTION,
    HEAVY_TRAFFIC,
    SIGNAL_FAILURE,
    ROAD_BLOCK,
    PUBLIC_EVENT,
]
# =====================================================
# SOURCE TYPES
# =====================================================
SOURCE_TYPES = [
    CITIZEN_COMPLAINT,
    TRAFFIC_NEWS,
    SOCIAL_MEDIA,
]

SOURCE_WEIGHTS = [
    0.40,
    0.30,
    0.30,
]
# =====================================================
# TIME WINDOWS
# =====================================================
TIME_WINDOWS = {
    "Morning Peak": {
        "start": "06:00",
        "end": "10:00",
        "traffic_multiplier": 1.30,
    },
    "Normal Hours": {
        "start": "10:00",
        "end": "16:00",
        "traffic_multiplier": 1.00,
    },
    "Evening Peak": {
        "start": "16:00",
        "end": "20:00",
        "traffic_multiplier": 1.40,
    },
    "Moderate Traffic": {
        "start": "20:00",
        "end": "23:00",
        "traffic_multiplier": 0.80,
    },
    "Night": {
        "start": "23:00",
        "end": "06:00",
        "traffic_multiplier": 0.40,
    },
}
# =====================================================
# VEHICLE COUNT RULES
# =====================================================
VEHICLE_COUNT_RULES = {
    HIGHWAY: {
        "min": 80,
        "max": 180,
    },
    ARTERIAL: {
        "min": 60,
        "max": 140,
    },
    URBAN: {
        "min": 30,
        "max": 100,
    },
    RESIDENTIAL: {
        "min": 5,
        "max": 40,
    },
}
# =====================================================
# LANES BLOCKED RULES
# =====================================================
LANES_BLOCKED_RULES = {
    ACCIDENT: {
        "min": 1,
        "max": 3,
    },
    CONSTRUCTION: {
        "min": 1,
        "max": 2,
    },
    HEAVY_TRAFFIC: {
        "min": 0,
        "max": 0,
    },
    SIGNAL_FAILURE: {
        "min": 0,
        "max": 0,
    },
    ROAD_BLOCK: {
        "min": 1,
        "max": 4,
    },
    PUBLIC_EVENT: {
        "min": 1,
        "max": 3,
    },
}
# =====================================================
# SEVERITY RULES
# =====================================================
SEVERITY_RULES = {
    ACCIDENT: {
        LOW: 0.15,
        MEDIUM: 0.35,
        HIGH: 0.35,
        CRITICAL: 0.15,
    },
    CONSTRUCTION: {
        LOW: 0.30,
        MEDIUM: 0.50,
        HIGH: 0.20,
    },
    HEAVY_TRAFFIC: {
        LOW: 0.20,
        MEDIUM: 0.50,
        HIGH: 0.30,
    },
    SIGNAL_FAILURE: {
        LOW: 0.20,
        MEDIUM: 0.50,
        HIGH: 0.30,
    },
    ROAD_BLOCK: {
        LOW: 0.10,
        MEDIUM: 0.30,
        HIGH: 0.40,
        CRITICAL: 0.20,
    },
    PUBLIC_EVENT: {
        LOW: 0.25,
        MEDIUM: 0.50,
        HIGH: 0.25,
    },
}
# =====================================================
# CONGESTION RULES
# =====================================================

CONGESTION_RULES = {
    LOW_CONGESTION: {
        "vehicle_count": (0, 40),
        "blocked_lanes": (0, 0),
    },
    MEDIUM_CONGESTION: {
        "vehicle_count": (41, 80),
        "blocked_lanes": (0, 1),
    },
    HIGH_CONGESTION: {
        "vehicle_count": (81, 130),
        "blocked_lanes": (1, 2),
    },
    SEVERE_CONGESTION: {
        "vehicle_count": (131, 200),
        "blocked_lanes": (2, 4),
    },
}
# =====================================================
# SUGGESTED ACTION RULES
# =====================================================
SUGGESTED_ACTION_RULES = {
    ACCIDENT: "Dispatch Traffic Police and Ambulance",
    CONSTRUCTION: "Recommend Alternate Route",
    HEAVY_TRAFFIC: "Increase Green Signal Duration",
    SIGNAL_FAILURE: "Repair Traffic Signal Immediately",
    ROAD_BLOCK: "Clear Road Obstruction and Divert Traffic",
    PUBLIC_EVENT: "Implement Temporary Traffic Diversion",
}
# =====================================================
# COMPLAINT TEMPLATES
# =====================================================
COMPLAINT_TEMPLATES = {
    CITIZEN_COMPLAINT: [
        "Heavy traffic reported near {location} due to {incident}.",
        "Vehicles have been stuck near {location} because of {incident}.",
        "Traffic movement is extremely slow around {location}.",
        "Long queues of vehicles observed near {location}.",
        "Please take action as congestion is increasing near {location}.",
    ],
    TRAFFIC_NEWS: [
        "Authorities reported {incident} near {location}, affecting traffic flow.",
        "Traffic congestion has increased following {incident} at {location}.",
        "Officials advise commuters to avoid {location} due to {incident}.",
        "Traffic police are managing congestion near {location}.",
        "Diversions have been announced around {location}.",
    ],
    SOCIAL_MEDIA: [
        "Huge traffic jam near {location}! 😓",
        "Avoid {location}, traffic is crawling!",
        "Completely stuck at {location} because of {incident}.",
        "Looks like traffic won't move anytime soon near {location}.",
        "Anyone else stuck at {location}?",
    ],
}
# =====================================================
# SUMMARY TEMPLATES
# =====================================================
SUMMARY_TEMPLATES = {
    ACCIDENT: "Accident causing congestion near {location}.",
    CONSTRUCTION: "Road construction affecting traffic at {location}.",
    HEAVY_TRAFFIC: "Heavy traffic observed near {location}.",
    SIGNAL_FAILURE: "Signal failure disrupting traffic near {location}.",
    ROAD_BLOCK: "Road blockage causing congestion at {location}.",
    PUBLIC_EVENT: "Public event affecting traffic flow near {location}.",
}