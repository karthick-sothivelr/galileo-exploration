import os

from galileo import GalileoMetrics, Message, MessageRole
from galileo.config import GalileoPythonConfig
from galileo.dataset import Dataset
from galileo.experiment import Experiment
from galileo.prompt import Prompt
from galileo.resources.models.prompt_run_settings import PromptRunSettings

# Load the environment variables
from dotenv import load_dotenv
load_dotenv()

# Create a prompt template, or load it if it already exists
prompt = Prompt.get(name="My Prompt")
if not prompt:
    prompt = Prompt(
        name="My Prompt",
        messages=[
            Message(
                role=MessageRole.system,
                content="""
Galileo is the fastest way to ship reliable apps.
Galileo brings automation and insight to AI evaluations so you can
ship with confidence.
""",
            ),
            Message(role=MessageRole.user, content="{{input}}"),
        ],
    ).create()

# Create a dataset, or load it if it already exists
dataset = Dataset.get(name="My Dataset")
if not dataset:
    dataset = Dataset(
        name="My Dataset",
        content=[
            {"input": "What is Galileo?"},
            {"input": "What is Copernicus?"}
        ],
    ).create()

# Run the experiment
experiment = Experiment(
    name="My Experiment",
    prompt=prompt,
    dataset=dataset,
    metrics=[GalileoMetrics.correctness],
    project_name=os.environ.get("GALILEO_PROJECT"),
    prompt_settings=PromptRunSettings(model_alias="gpt-5-mini"),
).create()

# Show Galileo information
config = GalileoPythonConfig.get()
prompt_url = f"{config.console_url}prompts/{prompt.id}"
dataset_url = f"{config.console_url}datasets/{dataset.id}"
experiment_url = f"{config.console_url}project/{experiment.project_id}/experiments/{experiment.id}"

print()
print("🚀 GALILEO LOG INFORMATION:")
print(f"🔗 Prompt     : {prompt_url}")
print(f"🔗 Dataset    : {dataset_url}")
print(f"🔗 Experiment : {experiment_url}")
