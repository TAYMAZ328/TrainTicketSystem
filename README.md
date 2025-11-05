# TrainTicketSystem
A modular desktop application for simulating train operations using rule-based logic. Built collaboratively: `TAYMAZ328` developed the core engine and backend logic, while the UI was designed by `AmirsobhanParsa`. The app evaluates train states, manages ticketing, and other train-related actions based on operational rules. 

## Train Management
- Unique Train Configuration: Each train with distinct routes, capacities, and pricing
- Dynamic Scheduling: Automated and manual departure scheduling with 1-hour intervals
- Capacity Management: Fixed capacity with precise seat allocation
- Coach Classification: Three-tier wagon system (General, Special, VIP) with customizable room configurations
- Real-time Capacity Tracking: Live seat availability and occupancy monitoring

## Coach Configuration
- Multiple Coaches: Each train has a minimum of four separate wagons
- Room Allocation: Each wagon contains specified number of rooms
- Room Types: Three accommodation types:
    - 2-bed rooms
    - 4-bed rooms
    - 6-bed rooms

## Ticket Reservation System
- Unique Ticket Generation: Custom ticket IDs with comprehensive journey details
- Passenger Registration: Tickets issued under passenger's name
- Comprehensive Details: Tickets include train, wagon, bed number, and departure date/time
- Seat Selection: Interactive bed selection (2, 4, 6-bed rooms)
- Automated Validation: Real-time availability checks and booking constraints
- Conflict Prevention: Prevents duplicate bookings for same passenger on same date/time
- Single Berth Allocation: Each ticket corresponds to one specific bed

## Data Management
- File-based Persistence: CSV storage ensuring data survival between sessions
- Cascade Deletion: Removing a train automatically deletes all related wagons and tickets
- Capacity Release: Canceling tickets automatically frees up allocated berths
- Data Integrity: Comprehensive validation and detailed error handling

## Analytics & Reporting
- Revenue Analysis: Sales profit per train and per wagon
- Performance Metrics:
    - Best-selling Trip
    - Best-selling Train
    - Best-selling Trip of specific Train
    - Best-selling wagon of specific Train
- Weekly Reporting: Comprehensive analytics from Saturday to Friday

## User Interface
- Modern GUI: Intuitive graphical interface for all operations
- User-friendly Design: Streamlined workflow for ticket agents and administrators
- Ticket PDF Generation: Professional PDF design and elegant ticket layouts
---

## Installation
clone the repo:
```bash
git clone https://github.com/TAYMAZ328/TrainTicketSystem
cd TrainTicketSystem
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Run the application:
```bash
python Main.py
```