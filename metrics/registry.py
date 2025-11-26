class MetricRegistry:
    """Registry for all metric subclasses."""

    _registry = []

    @classmethod
    def register(cls, metric_cls):
        cls._registry.append(metric_cls)
        return metric_cls

    @classmethod
    def all_metrics(cls):
        return cls._registry


class MetricRunner:
    """Runs all registered metrics."""

    def __init__(self, df):
        self.df = df
        self.metrics = [metric(df) for metric in MetricRegistry.all_metrics()]

    def run(self):
        for metric in self.metrics:
            metric.calculate()

    def as_dict(self):
        return {m.name: m for m in self.metrics}
