setup:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
run:
	streamlit run app/app.py
ingest:
	python -m src.ingest
build-index:
	python -m app.rag.build_index
