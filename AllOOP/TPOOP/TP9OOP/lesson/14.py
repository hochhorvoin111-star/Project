"""Create a CPU class."""
class CPU:
    def __init__(self, model):
        # Store the CPU model
        self.model = model


"""Create a RAM class."""
class RAM:
    def __init__(self, capacity):
        # Store the RAM capacity
        self.capacity = capacity


"""Create a Computer class."""
class Computer:
    def __init__(self, cpu_model, ram_capacity):

        # Create a CPU object inside Computer
        self.cpu = CPU(cpu_model)

        # Create a RAM object inside Computer
        self.ram = RAM(ram_capacity)

    def show_specs(self):
        # Display computer specifications
        print("CPU:", self.cpu.model)
        print("RAM:", self.ram.capacity, "GB")


# Create a Computer object
computer = Computer("Intel Core i7", 16)

# Display computer specifications
computer.show_specs()