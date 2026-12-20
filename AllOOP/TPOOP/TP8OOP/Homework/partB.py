""" Part B: Implement Child Classes """

import statistics


class NumericalProcessor(DataProcessor):
    
    """Processes numerical data: cleans it and computes basic totals."""

    def __init__(self, data):
        super().__init__(data)
        self.result = None

    def process(self):
        # Keep only numeric values (ignore bad entries like None or text)
        self.result = [x for x in self.data if isinstance(x, (int, float))]
        return self.result

    def summary(self):
        if self.result is None:
            self.process()
        if not self.result:
            return "No numerical data to summarize."
        return (f"Numerical Summary: count={len(self.result)}, "
                f"sum={sum(self.result)}, "
                f"min={min(self.result)}, max={max(self.result)}")


class StatisticalProcessor(DataProcessor):
    """Calculates statistical information about the data."""

    def __init__(self, data):
        super().__init__(data)
        self.stats = None

    def process(self):
        values = [x for x in self.data if isinstance(x, (int, float))]
        if not values:
            self.stats = {}
            return self.stats
        self.stats = {
            "mean": statistics.mean(values),
            "median": statistics.median(values),
            "std_dev": statistics.stdev(values) if len(values) > 1 else 0.0,
            "variance": statistics.variance(values) if len(values) > 1 else 0.0,
        }
        return self.stats

    def summary(self):
        if self.stats is None:
            self.process()
        if not self.stats:
            return "No data to analyze."
        return ("Statistical Summary: "
                f"mean={self.stats['mean']:.2f}, "
                f"median={self.stats['median']:.2f}, "
                f"std_dev={self.stats['std_dev']:.2f}, "
                f"variance={self.stats['variance']:.2f}")