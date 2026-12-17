# Ontologies for LLMs and Agents: runnable examples
 
Companion code for the blog post **Ontologies for LLM Engineers: Connecting Text, Knowledge, and Logic**.
 
Read the post: https://mibrahim210.vercel.app/blog/ontology-llm-agent-harness/ontologies-for-llms-and-agents
 
## What's inside
 
| File | What it shows |
|---|---|
| `catalogue.ttl` | The bookshop vocabulary and facts (Turtle) |
| `book-query.rq` | SPARQL query for books by Frank Herbert, using a subclass property path |
| `query_bookshop.py` | Runs the query and checks the two RDFS inferences (`dune_ebook` is a Book, `frank_herbert` is an Author) |
| `refund-shapes.ttl` | SHACL shapes for the refund example |
| `validate_refund_demo.py` | Parser, SHACL validation, and policy checks across six proposal cases, plus missing-type, multiple-order, and conflicting-status cases. No refund is executed. |
| `memory_demo.py` | Replacing a customer's current preference and timestamp in an RDF memory graph |
 
## Run the examples
 
Requires Python 3.9+.
 
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
 
python query_bookshop.py
python validate_refund_demo.py
python memory_demo.py
```
 
Each script asserts its expected results and prints a short summary, so a clean run means the examples behave as described in the post.
 
## Notes
 
- The `handle_refund` function in the post is an application sketch. Its parser, services, policy layer, and executor are illustrated here by small stand-ins, not a production system.
- All prices, order records, and business rules are illustrative.
 
