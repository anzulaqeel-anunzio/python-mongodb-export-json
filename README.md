# MongoDB Collection Export (JSON) (Python)

A customized script to export MongoDB collections to JSON files, handling simplified JSON conversions (e.g., converting `ObjectId` to string).

## Features

-   **Export to JSON**: Dumps specific collections to `.json` files.
-   **JSON Friendly**: Converts MongoDB extended types (ObjectId, datetime) to standard JSON strings.
-   **Query Filter**: Optional filtering (e.g., only export users created after 2024).

## Installation

1.  **Clone the repository**
2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run MongoDB**: Ensure you have a MongoDB instance accessible.

## Usage

```bash
# Export all documents from 'users' collection
python run_export.py --db mydatabase --collection users --out users.json
```

## Contact

Developed for Anunzio International by Anzul Aqeel.
Contact +971545822608 or +971585515742.

## License

MIT


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
