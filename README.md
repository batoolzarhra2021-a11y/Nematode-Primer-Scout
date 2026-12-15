# Nematode 18S & 28S Primer Scout
AI-assisted candidate primer extraction from published scientific PDFs. Upload one or more PDFs, extract candidates, inspect source page and context, optionally request Gemini analysis, edit and accept/reject records, then export CSV or accepted Excel records.

## Streamlit Community Cloud
Upload app.py, extractor.py, requirements.txt and README.md to GitHub. Create a Streamlit app from the main branch with app.py as entrypoint. In Advanced settings / Secrets set `GEMINI_API_KEY = "your-key"` (optional). Never commit credentials. The default model is gemini-3-flash-preview, inherited from the midterm; set GEMINI_MODEL as an environment variable if necessary. Model availability and quota must be checked during deployment. Without a key the extraction and review workflow still works.

## Local use
Python 3.11 recommended. Run `pip install -r requirements.txt` then `streamlit run app.py`. Optionally set GEMINI_API_KEY in an untracked .env file. Open the local URL shown in the terminal.

## Limitations
Heuristic extraction finds contiguous 15–40 character DNA candidates near relevant keywords. It may miss split sequences, distant table headers, image-only PDFs and supplements; table extraction is not guaranteed. Names, target and direction are provisional, and known D2A/D3B hints are inherited from the original project. Repeated sequences are flagged rather than discarded so evidence is retained. Gemini suggestions do not overwrite human-reviewed fields. Neither extraction nor AI establishes PCR specificity, orientation or experimental suitability. Use published non-confidential documents; selected excerpts are transmitted to Gemini only with consent. Review records are session-local and should be downloaded before closing the app.

## Evaluation
Compare manual extraction with assisted extraction including verification time on the same published papers. Record correct, missed and false candidates against a manually checked reference. Ask two independent users to complete the workflow and record feedback; document actual changes. No utility or usability results are claimed here.
