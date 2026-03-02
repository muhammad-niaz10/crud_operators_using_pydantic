User Management & Text Analysis API

This is a FastAPI project for managing users and analyzing their review text.
Data is stored in JSON files instead of using a database.

Features

Create, update, delete, and view users
Auto-generated unique user ID for each user
Input validation for name, phone, email, and age
Pakistani phone number format validation
Partial update support (only provided fields update)
Review text analysis including:
uppercase letter count
special character count (spaces ignored)
total word count
review length without spaces

Simple file-based storage suitable for learning and small projects
Automatic JSON read/write handling
