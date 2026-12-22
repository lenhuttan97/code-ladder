"""Run many jobs, keep the good results, and report the failures."""
from concurrent.futures import Executor, as_completed
from dataclasses import dataclass, field


@dataclass
class Report:
    results: dict = field(default_factory=dict)
    errors: dict = field(default_factory=dict)


def run_all(pool: Executor, work, jobs) -> Report:
    report = Report()
    futures = {pool.submit(work, job): job for job in jobs}
    for future in as_completed(futures):
        job = futures[future]
        if error := future.exception():
            report.errors[job] = error
        else:
            report.results[job] = future.result()
    return report
