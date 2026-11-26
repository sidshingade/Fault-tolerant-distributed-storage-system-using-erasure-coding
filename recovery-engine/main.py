import requests
import time

NODES = [
    "http://node1:8000",
    "http://node2:8000",
    "http://node3:8000",
    "http://node4:8000"
]

def check_nodes():

    while True:

        for node in NODES:

            try:

                response = requests.get(f"{node}/health")

                print(f"{node} : {response.status_code}")

            except Exception:

                print(f"{node} FAILED")

                recover_node(node)

        time.sleep(5)

def recover_node(node):

    print(f"Recovering chunks from failed node {node}")

if __name__ == "__main__":

    check_nodes()