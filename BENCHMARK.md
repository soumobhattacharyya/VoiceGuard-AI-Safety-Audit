# Benchmark Record

Run: PYTHONPATH=src python -m voiceguard.simulator --calls 100000 --seed 42

This is a synthetic in-memory policy-engine microbenchmark. Record actual runtime, throughput, CPU, OS and Python version from the target evaluation machine. It excludes speech recognition, HTTP/API overhead, network and persistence. It is not a production throughput guarantee.
