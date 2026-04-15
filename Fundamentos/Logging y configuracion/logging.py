import logging

logging.basicConfig(filename="app.log", level=logging.INFO, format="%(asctime)s - "
"%(levelname)s - %(message)s")

logging.debug("Debug de la API")
logging.info("Informacion de la conexion a la API")
logging.error("Error al conectar a la API")
logging.warning("Error al conectar a la API")
logging.critical("Desconexion de la API")