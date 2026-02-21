from pymongo import MongoClient

uri = "mongodb+srv://sitialaydaazzahro_db_user:bigdata123@cluster0.ztqjbdn.mongodb.net/?appName=Cluster0"

client = MongoClient(uri)

try:
    client.admin.command("ping")
    print("Koneksi berhasil!")
except Exception as e:
    print("Koneksi gagal:", e)