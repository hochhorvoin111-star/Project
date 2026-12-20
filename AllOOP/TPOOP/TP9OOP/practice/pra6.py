
"""Researcher class: stores researcher information."""
class Researcher:
    def __init__(self, name, researcher_id):
        self.name = name
        self.researcher_id = researcher_id


"""Dataset class: stores dataset information."""
class Dataset:
    def __init__(self, name, file_path, num_records):
        self.name = name
        self.file_path = file_path
        self.num_records = num_records


"""Experiment class: stores experiment information."""
class Experiment:
    def __init__(self, experiment_name, model_name):
        self.experiment_name = experiment_name
        self.model_name = model_name


"""DataScienceProject class: manages project resources."""
class DataScienceProject:
    def __init__(self, project_name):
        self.project_name = project_name

        # Lists for independently created objects
        self.researchers = []
        self.datasets = []

        # List for experiments created by the project
        self.experiments = []

    def add_researcher(self, researcher):
        """Add a Researcher object to the project."""
        self.researchers.append(researcher)
        print(f"Researcher {researcher.name} added.")

    def add_dataset(self, dataset):
        """Add a Dataset object to the project."""
        self.datasets.append(dataset)
        print(f"Dataset {dataset.name} added.")

    def add_experiment(self, experiment_name, model_name):
        """Create an Experiment object and add it to the project."""

        # Create a new Experiment object
        experiment = Experiment(experiment_name, model_name)

        # Store the experiment in the project
        self.experiments.append(experiment)

        print(f"Experiment {experiment_name} added.")

    def show_project_summary(self):
        """Display all project members, datasets, and experiments."""

        print(f"\n===== PROJECT: {self.project_name} =====")

        # Display researchers
        print("\n--- Researchers ---")

        for researcher in self.researchers:
            print(
                f"ID: {researcher.researcher_id}, "
                f"Name: {researcher.name}"
            )

        # Display datasets
        print("\n--- Datasets ---")

        for dataset in self.datasets:
            print(f"Name: {dataset.name}")
            print(f"File Path: {dataset.file_path}")
            print(f"Records: {dataset.num_records}")

        # Display experiments
        print("\n--- Experiments ---")

        for experiment in self.experiments:
            print(f"Experiment: {experiment.experiment_name}")
            print(f"Model: {experiment.model_name}")

        # Display project totals
        print("\n--- Project Summary ---")
        print("Total Researchers:", len(self.researchers))
        print("Total Datasets:", len(self.datasets))
        print("Total Experiments:", len(self.experiments))


# 1. Create Researcher objects
r1 = Researcher("Dara", "R001")
r2 = Researcher("Sokha", "R002")
r3 = Researcher("Vanna", "R003")


# 2. Create Dataset objects
d1 = Dataset("Student Performance", "data/students.csv", 1000)
d2 = Dataset("House Prices", "data/houses.csv", 2500)


# 3. Create a DataScienceProject object
project = DataScienceProject("Student Performance Prediction")


# 4. Add researchers to the project
project.add_researcher(r1)
project.add_researcher(r2)
project.add_researcher(r3)


# 5. Add datasets to the project
project.add_dataset(d1)
project.add_dataset(d2)


# 6. Add experiments to the project
project.add_experiment("Experiment 1", "Linear Regression")
project.add_experiment("Experiment 2", "Decision Tree")
project.add_experiment("Experiment 3", "Random Forest")


# 7. Display project summary
project.show_project_summary()
