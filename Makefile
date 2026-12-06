.PHONY: install run test benchmark clean
install:
	python -m pip install -r requirements.txt
run:
	PYTHONPATH=src uvicorn voiceguard.api:app --host 0.0.0.0 --port 8000
test:
	PYTHONPATH=src pytest -q
benchmark:
	PYTHONPATH=src python -m voiceguard.simulator --calls 100000 --seed 42
clean:
	rm -f voiceguard_audit.db
	rm -rf .pytest_cache
