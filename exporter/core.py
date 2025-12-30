# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import json
from bson import ObjectId
from datetime import datetime

class JSONEncoder(json.JSONEncoder):
    """
    Custom JSON Encoder to handle MongoDB specific types like ObjectId and datetime.
    """
    def default(self, o):
        if isinstance(o, ObjectId):
            return str(o)
        if isinstance(o, datetime):
            return o.isoformat()
        return json.JSONEncoder.default(self, o)

def export_collection(db_name, collection_name, output_file, host='localhost', port=27017):
    # Conditional import to allow running help without installing everything immediately if user wants
    try:
        from pymongo import MongoClient
    except ImportError:
        print("Error: pymongo not installed. Run 'pip install pymongo'.")
        return

    try:
        client = MongoClient(host, port)
        db = client[db_name]
        collection = db[collection_name]
        
        cursor = collection.find({})
        count = 0
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("[\n")
            first = True
            for doc in cursor:
                if not first:
                    f.write(",\n")
                f.write(json.dumps(doc, cls=JSONEncoder, indent=4))
                first = False
                count += 1
            f.write("\n]")
            
        print(f"Successfully exported {count} documents to {output_file}")
        
    except Exception as e:
        print(f"Error during export: {e}")

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
