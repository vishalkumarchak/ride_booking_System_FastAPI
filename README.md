# Ride Booking System

## Overview
The Ride Booking System is a FastAPI application designed to facilitate ride booking, real-time location tracking, fare estimation, and user management. It includes an admin panel for managing users and drivers.

## Features
- **User Registration**: Users can register and manage their profiles.
- **Real-Time Location Tracking**: Users can share their location for ride matching.
- **Ride Booking**: Users can book rides and view their ride history.
- **Fare Estimation**: Users can estimate ride fares before booking.
- **Admin Panel**: Admins can manage users and drivers, and view reports.

## Technologies Used
- FastAPI: A modern web framework for building APIs with Python.
- MySQL: A relational database management system for storing user and ride data.
- SQLAlchemy: An ORM for database interactions.
- Alembic: A database migration tool for SQLAlchemy.

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd ride-booking-system
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Configure the database connection in `app/core/config.py`.

5. Run database migrations:
   ```
   alembic upgrade head
   ```

6. Start the FastAPI application:
   ```
   uvicorn app.main:app --reload
   ```

## API Documentation
The API documentation can be accessed at `http://localhost:8000/docs` after starting the application.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License.