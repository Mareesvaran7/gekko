# Architecture

- `src/utils.py` holds small helpers shared by the services.
- `src/user_service.py` creates and finds users.
- `src/payment_service.py` charges a user.
- `src/notification_service.py` builds the message sent after a payment.
- `src/app.py` ties the services together.
