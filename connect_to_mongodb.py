"""This script connects to the MongoDB and returns a MongoDB document if it matches the fullname & app lock entered by the user."""
try:
	# Importing PyMongo to connect the application to the database.
	from pymongo import MongoClient


	def connect_to_mongodb(full_name, app_lock):
		"""This function is used to connect to the MongoDB and will return the user details if they are already present & their fullname and app lock is found in database."""
		uri = "mongodb+srv://sma-cluster.nwhhppa.mongodb.net/?authSource=%24external&authMechanism=MONGODB-X509&retryWrites=true&w=majority&appName=SMA-cluster"  # Cluster name
		client = MongoClient(uri, tls=True, tlsCertificateKeyFile='../X509-cert-7211405969915371197.pem')  # Path to key file
		db = client['User-Data']  # Database name
		collection = db['user_data']  # Collection name
		return collection.find_one({'full_name': full_name, 'app_lock': app_lock})

except Exception:
	raise ConnectionError("Failed Connection to MongoDB")
