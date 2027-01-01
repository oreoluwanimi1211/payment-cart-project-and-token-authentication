# Django REST Framework API Documentation

## Project Overview

This project is a REST API built with Django and Django REST Framework. It manages products, product categories, customers' orders, and order items.

The API supports creating products, associating products with categories, creating orders containing multiple products, retrieving orders, and updating existing orders.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Postman

## API Base URL

```text
http://127.0.0.1:8000/
```

## 1. Product Management

### Create a Product

**Method:** POST

**Endpoint:**

```text
/store/products/
```

**Request Body:**

```json
{
    "name": "Nike Air Max",
    "category": 2,
    "description": "Black Nike sneakers",
    "price": 150.00,
    "slug": "nike-air-max"
}
```

The category value represents an existing category ID.

### Create a Product With a New Category

To create a category and product in one request, the Product serializer must support nested category creation.

**Example Request Body:**

```json
{
    "name": "Nike Air Max",
    "category": {
        "name": "Sports Shoes",
        "slug": "sports-shoes"
    },
    "description": "Black Nike sneakers",
    "price": 150.00,
    "slug": "nike-air-max"
}
```

The serializer must implement the necessary nested `create()` logic before accepting this request.

## 2. Order Management

### Create an Order

**Method:** POST

**Endpoint:**

```text
/store/orders/
```

**Request Body:**

```json
{
    "items": [
        {
            "product": 1,
            "quantity": 2
        },
        {
            "product": 2,
            "quantity": 1
        }
    ]
}
```
'''
{
    "items":[
        {
            "product": 5,
            "quantity": 4
        }
    ]
}
'''

'''
{
    "order_id": "6c6bbbb3-98e5-4e82-a115-a56ab564d6da",
    "created_at": "2026-12-28T16:47:12.842284Z",
    "items": [
        {
            "product": 5,
            "quantity": 4
        }
    ],
    "total_price": 412.0
}
'''

Each product value represents an existing product ID.

The order serializer uses a custom `create()` method to:

1. Extract the order items from the validated data.
2. Create the order.
3. Loop through the submitted items.
4. Create each OrderItem associated with the new order.
5. Return the created order.

### Retrieve an Order

**Method:** GET

**Endpoint:**

```text
/store/orders/<order_id>/
```

Example:

```text
/store/orders/ed98cf6d-0425-48ca-9c9f-c4c140211a83/
```

The order ID is a UUID.

### Update an Order

**Method:** PUT

**Endpoint:**

```text
/store/orders/<order_id>/
```

**Example Request Body:**

```json
{
    "items": [
        {
            "product": 1,
            "quantity": 5
        },
        {
            "product": 2,
            "quantity": 3
        }
    ]
}
```

The serializer requires a custom `update()` method to handle writable nested order items.

If the update implementation replaces existing items, the submitted items replace the previous order items.

## 3. Order Item Model

The OrderItem model connects an order to a product.

```python
class OrderItem(models.Model):
    order = models.ForeignKey(
        'Order',
        related_name='items',
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveBigIntegerField(default=0)
```

### Model Relationships

- One order has multiple order items.
- Each order item belongs to one order.
- Each order item references one product.
- Each order item stores the quantity ordered.

## 4. Order Total Calculation

The Order model calculates the total price using its related order items.

```python
@property
def total_price(self):
    items = self.items.all()
    total = sum(
        item.product.price * item.quantity
        for item in items
    )
    return total
```

The calculation multiplies each product's price by its ordered quantity and adds the results.

## 5. HTTP Response Codes

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 202 | Accepted |
| 400 | Bad Request |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 500 | Internal Server Error |

## 6. Testing With Postman

To test the API:

1. Start the Django development server.
2. Open Postman.
3. Select the required HTTP method.
4. Enter the API endpoint.
5. Select Body.
6. Choose raw.
7. Select JSON.
8. Enter the request data.
9. Click Send.
10. Inspect the response and status code.

For JSON requests, use:

```text
Content-Type: application/json
```

## 7. Running the Project Locally

Clone the repository:

```bash
git clone <repository-url>
```

Navigate into the project directory:

```bash
cd <project-directory>
```

Create a virtual environment:

```bash
python -m venv env
```

Activate the virtual environment on Windows:

```bash
env\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply database migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

The development server runs at:

```text
http://127.0.0.1:8000/
```

## 8. Important Development Notes

- Model field names are case-sensitive.
- Use lowercase field names such as `product` and `quantity`.
- Use the correct database IDs when referencing foreign keys.
- Nested serializers require custom creation or update logic when writing related objects.
- Read-only serializer fields are excluded from incoming validated data.
- UUID fields identify orders using unique identifiers.
- Changes to model definitions might require database migrations.
- Changes to serializer methods do not require migrations.

## Project Status

The following functionality has been implemented or explored:

- Product creation.
- Product and category relationships.
- Nested order creation.
- Multiple products in one order.
- Order item quantity management.
- Automatic order total calculation.
- Order retrieval.
- Order update logic.
- API testing with Postman.


# Product Management API

## 1. Project Overview

This project is a RESTful API built with Django and Django REST Framework (DRF).

It provides endpoints for managing products and categories. Users interact with the API through HTTP requests and JSON responses.

The API supports:
- Creating products.
- Retrieving products.
- Retrieving a single product.
- Updating products.
- Partially updating products.
- Deleting products.
- Assigning products to categories using category IDs.

## 2. Technologies Used

- Python 3.14
- Django 6.1
- Django REST Framework
- SQLite
- Postman
- JSON

## 3. Product Data Structure

The product API supports the following fields:

| Field | Description |
|---|---|
| id | Unique product identifier |
| name | Product name |
| category | Category primary key (ID) |
| description | Product description |
| price | Product price |
| slug | Product URL identifier |

Note: The exact required fields depend on the model and serializer configuration.

## 4. API Base URL

Local development:

```http
http://127.0.0.1:8000/
```

Product endpoint:

```http
/api/products/
```

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/products/` | Retrieve all products |
| POST | `/api/products/` | Create a product |
| GET | `/api/products/1/` | Retrieve one product |
| PUT | `/api/products/1/` | Update entire product |
| PATCH | `/api/products/1/` | Update selected fields |
| DELETE | `/api/products/1/` | Delete a product |

Replace `1` with the actual product ID.

## 6. Testing with Postman

### A. Create a Product

Method: POST

URL:

```http
http://127.0.0.1:8000/api/products/
```
<!-- updating product from postman {JSON raw data} -->
Body → raw → JSON:
<!-- {
    "name": [
        "This field is required."
    ],
    "category": [
        "This field is required."
    ],
    "price": [
        "This field is required."
    ] -->
```json
{
    "name": "Samsung Galaxy S25",
    "category": 2,
    "description": "Latest Samsung smartphone",
    "price": "850000.00"
}
```

Important:
- The category field expects an existing category ID.
- The price must be a valid number.
- The name must be a string.

### B. Retrieve All Products

Method: GET

```http
http://127.0.0.1:8000/api/products/
```

This returns the available products.

### C. Retrieve a Single Product

Method: GET

```http
http://127.0.0.1:8000/api/products/1/
```

This returns the product associated with ID 1.

### D. Update a Product Using PUT

Method: PUT

```http
http://127.0.0.1:8000/api/products/1/
```

Body:

```json
{
    "name": "Samsung Galaxy S25 Ultra",
    "category": 2,
    "description": "Updated Samsung smartphone",
    "price": "950000.00"
}
```

PUT sends the complete required product representation.

### E. Update a Product Using PATCH

Method: PATCH

```http
http://127.0.0.1:8000/api/products/1/
```

Body:

```json
{
    "name": "Samsung Galaxy S25",
    "price": "900000.00"
}
```

PATCH updates only the fields supplied.

For example:
- Updating the name does not change the price.
- Updating the price does not change the name.
- The existing category remains unchanged if you omit it.

You do not need to include the category ID when updating only the name and price.

### F. Delete a Product

Method: DELETE

```http
http://127.0.0.1:8000/api/products/1/
```

This deletes the product associated with ID 1.

## 7. Understanding PUT and PATCH

| PUT | PATCH |
|---|---|
| Full update | Partial update |
| Requires all required fields | Requires only supplied fields |
| Replaces the resource representation | Changes selected fields |
| Include category ID | Category ID is optional when unchanged |

## 8. Category Relationship

Products are associated with categories through a ForeignKey relationship.

For example:

```python
category = models.ForeignKey(
    Category,
    on_delete=models.CASCADE
)
```

DRF represents this relationship using the category's primary key.

Example:

```json
{
    "name": "Laptop",
    "category": 2,
    "price": "750000.00"
}
```

Here, `2` represents the category ID.

If you want to create a product under a new category, create the category first through your category creation endpoint. Then use the returned category ID when creating the product.

## 9. Common API Errors

| Error | Possible cause |
|---|---|
| 400 Bad Request | Invalid request data |
| 404 Not Found | Product ID does not exist |
| 405 Method Not Allowed | Unsupported HTTP method |
| This field is required | Missing required serializer field |
| Incorrect type | Wrong data type supplied |
| Not a valid string | A field expected a string but received another type |

## 10. Running the Project

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate into the project:

```bash
cd productpayment
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

The API is now available at:

```http
http://127.0.0.1:8000/
```

## 11. API Testing

Postman is used to test the API.

Testing includes:

- Creating products.
- Retrieving product records.
- Updating product information.
- Testing partial updates.
- Deleting products.
- Validating category relationships.
- Checking API responses and error messages.

## 12. Future Improvements

- User authentication and authorization.
- Product image uploads.
- Product search and filtering.
- Pagination.
- Product stock management.
- API documentation using Swagger.
- Automated API testing.

## 13. Author

Developed as a Django REST Framework backend project.

**Project Focus:** Backend API Development, Database Relationships, CRUD Operations, API Testing and Documentation.

## 14. JWT Authentication

This project uses JSON Web Token (JWT) authentication through Django REST Framework and Simple JWT.

JWT authentication allows users to access protected API endpoints using an access token instead of sending their username and password with every request.

### A. Install Simple JWT

```bash
pip install djangorestframework-simplejwt
```

Add the authentication class to your Django REST Framework settings:

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
}
```

### B. Configure JWT URLs

In your project's `urls.py`:

```python
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
```

### C. Generate a Django SECRET_KEY

Generate a secure Django secret key using:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Store the generated key in your environment variables rather than exposing it in your source code.

### D. Obtain JWT Tokens Using Postman

To authenticate a user, send a POST request.

**Method:** POST

**URL:**

```http
http://127.0.0.1:8000/api/token/
```

**Body → raw → JSON:**

```json
{
    "username": "your_username",
    "password": "your_password"
}
```

Click Send.

A successful response returns:

```json
{
    "refresh": "your_refresh_token",
    "access": "your_access_token"
}
```

The access token authenticates API requests. The refresh token obtains a new access token when the current one expires.

### E. Authenticate API Requests Using Bearer Token

After obtaining your access token, use it to access protected endpoints.

In Postman:

1. Open the API request.
2. Select the Authorization tab.
3. Under Auth Type, select Bearer Token.
4. Paste your access token into the Token field.
5. Click Send.

Postman automatically sends the authorization header:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

### F. Refresh an Expired Access Token

When your access token expires, request a new one.

**Method:** POST

**URL:**

```http
http://127.0.0.1:8000/api/token/refresh/
```

**Body → raw → JSON:**

```json
{
    "refresh": "your_refresh_token"
}
```

A successful response returns a new access token.

### G. Protect API Endpoints

You can protect individual views using DRF permissions.

Example:

```python
from rest_framework.permissions import IsAuthenticated

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
```

Only authenticated users are allowed to access this endpoint.

### H. Associate Orders With Authenticated Users

When creating an order, associate it with the currently authenticated user.

Example:

```python
def perform_create(self, serializer):
    serializer.save(user=self.request.user)
```

This removes the need to manually provide the user ID when creating an order.

### I. JWT Authentication Testing

| Test | Expected Result |
|---|---|
| Login with correct credentials | Access and refresh tokens returned |
| Login with incorrect credentials | Authentication error |
| Access protected endpoint without token | 401 Unauthorized |
| Access protected endpoint with valid token | Request accepted |
| Access endpoint with expired token | Authentication error |
| Refresh token request | New access token returned |

### J. Security Considerations

- Keep your Django SECRET_KEY private.
- Never upload access or refresh tokens to GitHub.
- Store sensitive environment variables in `.env`.
- Use HTTPS in production.
- Set appropriate permissions on protected endpoints.
- Validate user ownership when retrieving or modifying personal records.

**Authentication Technology:** JWT

**Library:** djangorestframework-simplejwt

**Testing Tool:** Postman

# Paystack Payment Integration Documentation

## 1. Overview

This project integrates Paystack as a payment gateway for processing customer payments.

The integration allows customers to initiate payments, access the Paystack checkout page, and make payments using supported payment methods.

The integration is currently running in **Test Mode**.

## 2. Payment Initialization

The payment initialization process begins when a customer requests to pay for an order.

### Process

1. The customer selects an order for payment.
2. Django retrieves the order using its unique order ID.
3. The application prepares the payment details.
4. The application sends a payment initialization request to Paystack.
5. Paystack processes the request and returns an authorization response.
6. The application returns the authorization URL to the customer.

### Successful Initialization Response

HTTP Status: `200 OK`

```json
{
    "status": true,
    "message": "Authorization URL created",
    "data": {
        "authorization_url": "https://checkout.paystack.com/...",
        "access_code": "...",
        "reference": "T810610508342355"
    }
}
```

### Understanding the Response

| Field | Description |
|---|---|
| status | Indicates whether initialization succeeded. |
| message | Confirmation message from the application. |
| authorization_url | URL used to access Paystack checkout. |
| access_code | Unique checkout access code. |
| reference | Unique transaction reference used for verification. |

## 3. Paystack Checkout

After successful initialization, the customer is redirected to the authorization URL.

The checkout page displays the available payment methods.

### Supported Payment Methods

- Card payment.
- Bank transfer.
- Bank payment.
- USSD.

The checkout page also displays the customer's email address and the amount to be paid.

Example:

- Customer email: oladimejioreoluwa070@g...
- Amount: NGN 412
- Environment: Test Mode.

## 4. Testing Payment Transactions

Paystack provides test scenarios for checking different payment outcomes.

### Available Test Scenarios

**A. Successful Payment**

Simulates a successful transaction.

Expected behaviour:
- Paystack processes the test transaction.
- The customer returns to the configured callback URL.
- The application verifies the transaction reference.
- The order is marked as paid only after successful verification.

**B. Bank Authentication**

Tests a transaction requiring additional bank authentication.

**C. Declined Payment**

Simulates an unsuccessful transaction.

Expected behaviour:
- The application must not mark the order as paid.
- The customer receives an appropriate payment failure response.

## 5. Payment Verification

Payment initialization does not mean the transaction has been completed.

After checkout, the application must verify the transaction with Paystack using the transaction reference.

The verification process should:

1. Retrieve the transaction reference.
2. Send a verification request to Paystack.
3. Check the transaction status.
4. Confirm the transaction amount.
5. Confirm the transaction currency.
6. Confirm the reference belongs to the expected order.
7. Update the order's payment status only after successful verification.

**Security requirement:** Never trust the callback redirect alone as proof of payment. Verify the transaction directly with Paystack's API.

## 6. Order Payment Status

The Order model contains a payment status field:

```python
paid = models.BooleanField(default=False)
```

Expected behaviour:

- Before payment: `paid = False`
- After successful verification: `paid = True`
- After declined payment: `paid = False`

## 7. Payment Flow Architecture

```text
Customer
   |
   v
Select Order
   |
   v
Initiate Payment API
   |
   v
Django Payment View
   |
   v
Paystack API
   |
   v
Authorization URL
   |
   v
Paystack Checkout
   |
   v
Customer Makes Payment
   |
   v
Callback URL
   |
   v
Verify Transaction
   |
   v
Update Order Payment Status
```

## 8. Current Implementation Status

| Component | Status |
|---|---|
| Paystack account setup | Completed |
| Paystack test configuration | Completed |
| Payment initialization | Tested successfully |
| Authorization URL generation | Tested successfully |
| Checkout page | Tested successfully |
| Card payment | Awaiting transaction test |
| Bank transfer | Awaiting transaction test |
| Payment verification | Pending confirmation |
| Order payment status update | Pending confirmation |

## 9. Important Security Practices

- Store Paystack secret keys in environment variables.
- Never expose secret keys in frontend applications or GitHub repositories.
- Verify every transaction through Paystack's API.
- Validate payment amount and currency.
- Prevent duplicate payment verification from processing an order multiple times.
- Associate transactions with the correct order.
- Use HTTPS in production.

## 10. Conclusion

The Paystack payment initialization process has been implemented and tested successfully.

The application successfully communicates with Paystack, receives an authorization URL, and redirects customers to the checkout page.

The remaining implementation work involves completing transaction verification and updating the order payment status based on verified transaction results.

**Environment:** Django REST Framework, Python, Paystack API, Postman.

**Payment currency:** NGN (Nigerian Naira).

**Current mode:** Test Mode.