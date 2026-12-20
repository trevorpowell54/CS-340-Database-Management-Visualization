from pymongo import MongoClient
from bson.objectid import ObjectId

class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username, password):
        # Initializing the MongoClient. This helps to access the MongoDB
        # databases and collections.
        #
        # Connection Variables
        #
        USER = username
        PASS = password
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'
        #
        # Initialize Connection
        #
        self.client = MongoClient('mongodb://%s:%s@%s:%d/?authSource=admin' % (USER, PASS, HOST, PORT))
        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    # Complete this create method to implement the C in CRUD.
    def create(self, data):
        if data is not None:
            try:
                result = self.database.animals.insert_one(data)  # data should be dictionary
                return result.acknowledged  # Returns True if insert succeeded
            except Exception as e:
                print(f"Error inserting document: {e}")
                return False
        else:
            raise Exception("Nothing to save, because data parameter is empty")

    # Create method to implement the R in CRUD.
    def read(self, query):
        if query is not None:
            try:
                # find() returns a cursor; convert to a list per rubric
                cursor = self.database.animals.find(query)
                return list(cursor)
            except Exception as e:
                print(f"Error reading documents: {e}")
                return []
        else:
            return []

    # Create method to implement the U in CRUD.
    def update(self, query, update_data):
        if query is not None and update_data is not None:
            try:
                # Uses update_many to modify matching documents; expects update_data to use operators like {"$set": {...}}
                result = self.database.animals.update_many(query, update_data)
                return result.modified_count
            except Exception as e:
                print(f"Error updating documents: {e}")
                return 0
        else:
            raise Exception("Nothing to update, because query or update_data parameter is empty")

    # Create method to implement the D in CRUD.
    def delete(self, query):
        if query is not None:
            try:
                # Uses delete_many to remove matching documents
                result = self.database.animals.delete_many(query)
                return result.deleted_count
            except Exception as e:
                print(f"Error deleting documents: {e}")
                return 0
        else:
            raise Exception("Nothing to delete, because query parameter is empty")

