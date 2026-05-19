import yaml
import logging
from jinja2 import Environment, FileSystemLoader
from netmiko import Netmiko

logging.basicConfig(
    filename="lab_exercise.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

data = yaml.load(open("lab4_exercise.yml"), Loader=yaml.SafeLoader)

env = Environment(
    loader=FileSystemLoader("."),
    trim_blocks=True,
    lstrip_blocks=True
)

template = env.get_template("lab_config_template.j2")

for router in data["routers"]:
    try:
        config = template.render(router=router)

        net_connect = Netmiko(
            host=router["mgmt_ip"],
            username=router["username"],
            password=router["password"],
            port=router["port"],
            device_type=router["device_type"],
        )

        print(f"Logged into {router['hostname']} successfully")
        logging.info(f"Logged into {router['hostname']} successfully")

        output = net_connect.send_config_set(config.splitlines())
        print(output)

        net_connect.save_config()

        print(f"Pushed config into {router['hostname']} successfully")
        logging.info(f"Pushed config into {router['hostname']} successfully")

        net_connect.disconnect()

    except Exception as error:
        print(f"Error on {router['hostname']}: {error}")
        logging.error(f"Error on {router['hostname']}: {error}")

print("Done!")
