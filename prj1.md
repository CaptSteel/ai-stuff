Goal: 

Step 1 - extract required data from document            - done
Step 2 - verify extracted data                          - done
Step 3 - validate extracted data against system         - done
Step 4 [DECISION] - If match: allocate boarding pass, else call security



Engineering effort/steps:
- read document & supporting documents
- validate the data from documents + system



Solution
- upload doc                                        - python
- call LLM to extract data from doc                 - python + LLM provider (Ollama, OpenAI)
- send data from step 2 to 2nd LLM                  - python + LLM "
- send data from step 3 to 3rd LLM for comparison   - python + LLM + API endpoint (External sys)
- [DECISION] - Allocate boarding pass | Report      - python