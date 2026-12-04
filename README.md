# admin-users (indicacions)
Primer hem de posar en marxa el server de MongoDB:
```
docker run -d --name mongo -p 27017:27017 -v mongo_data:/data/db mongo:7
```
Després executem app.py
```
python3 -m venv venv
source venv/bin/activate
pip install flask pymongo
python app.py
```
Si python3 -m venv et dona error, instal·la primer el mòdul:
```
apt install python3-venv
```
## Mongodb-Compass (recomanat)

```
mongodb://localhost:27017
```
Com que el contenidor ja exposa el port 27017, funciona directament.
