# Book Backend API

This repository contains the backend API for **Book**, built with **Flask** and deployed on **PythonAnywhere**. The frontend is hosted separately on **Vercel**.

## Tech Stack

- **Python** + **Flask** – REST API
- **PythonAnywhere** – Backend hosting
- **Amazon S3** – Image storage
- **Amazon DynamoDB** – Book metadata storage
- **Vercel** – Frontend hosting

## How It Works

When a user uploads a book image:

1. The frontend requests an upload URL from the Flask API.
2. The backend generates a **pre-signed Amazon S3 URL**.
3. The frontend uploads the image directly to S3 using the pre-signed URL.
4. The backend stores the book information, including the **S3 object key (image location)**, in DynamoDB.
5. When book data is requested, the stored image location can be used to access the corresponding image in S3.
