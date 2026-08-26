from nornir import InitNornir    #pip install nornir_netmiko
from nornir_rich.functions import print_results
from nornir.core.task import Task, Result

def hello_world(task: Task) -> Result:
    return Result(host=task.host, result=f"{task.host.name} diga olá mundo!")

nr = InitNornir(
    runner={"plugin": "threaded", "options": {"num_workers": 20}},
    config_file="hosts.yaml"
    )

result = nr.run(task=hello_world)

print_result(result)