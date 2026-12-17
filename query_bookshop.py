"""Run the blog query and show the two RDFS type inferences."""
from pathlib import Path

from owlrl import DeductiveClosure, RDFS_Semantics
from rdflib import Graph, Namespace
from rdflib.namespace import RDF

ROOT = Path(__file__).resolve().parent
SHOP = Namespace("https://example.org/shop#")

if __name__ == "__main__":
    graph = Graph().parse(ROOT / "catalogue.ttl", format="turtle")
    rows = list(graph.query((ROOT / "book-query.rq").read_text()))
    assert [row.book for row in rows] == [SHOP.dune_ebook]
    print("Query result: dune_ebook")

    assert (SHOP.dune_ebook, RDF.type, SHOP.Book) not in graph
    assert (SHOP.frank_herbert, RDF.type, SHOP.Author) not in graph
    DeductiveClosure(RDFS_Semantics).expand(graph)
    assert (SHOP.dune_ebook, RDF.type, SHOP.Book) in graph
    assert (SHOP.frank_herbert, RDF.type, SHOP.Author) in graph
    print("Inferred: dune_ebook is a Book; frank_herbert is an Author")
