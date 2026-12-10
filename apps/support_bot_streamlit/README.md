# ShopEasy support bot (Streamlit)

A small chat app for Chapter 34 of the guide. It answers questions about the fictional ShopEasy policies in
`datasets/module07/shopeasy_policies/`, cites the policy section, refuses when the policies do not cover the question,
and lets you switch between **Gemini**, **OpenAI** and a **local model through Ollama**.

## Run on your computer

```
pip install -r requirements.txt
cp .streamlit/secrets.toml.example .streamlit/secrets.toml   # then add your key(s)
streamlit run app.py
```

For a local model: install Ollama from ollama.com, run `ollama pull llama3.2`, keep Ollama running, and choose
"Ollama (local)" in the sidebar. No API key is needed and no text leaves your computer.

## Deploy on Streamlit Community Cloud

1. Push your fork of this repository to GitHub (secrets.toml is ignored by Git).
2. Go to share.streamlit.io, choose **Create app**, select the repository, branch `main` and main file
   `apps/support_bot_streamlit/app.py`.
3. Under **Advanced settings > Secrets**, paste the contents of your secrets.toml.
4. Deploy. The Ollama option does not work in the cloud (there is no Ollama server there); use Gemini or OpenAI.

Retrieval uses TF-IDF (keyword-style vectors from scikit-learn) so the app needs no embedding calls. Swap in the
embedding retrieval from Notebook 10 for better results on paraphrased questions.
