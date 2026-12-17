from datetime import datetime, timezone
from rdflib import Graph, Namespace, Literal
from rdflib.namespace import RDF

SHOP = Namespace("https://example.org/shop#")
mem = Graph()
mem.add((SHOP.ebook_format, RDF.type, SHOP.BookFormat))

mem.set((SHOP.customer_42, SHOP.prefersFormat, SHOP.ebook_format))
mem.set((SHOP.customer_42, SHOP.preferenceUpdated,
         Literal(datetime.now(timezone.utc))))

if __name__ == "__main__":
    # Replace values again, as a second conversation update would.
    mem.set((SHOP.customer_42, SHOP.prefersFormat, SHOP.paperback_format))
    mem.set((SHOP.customer_42, SHOP.preferenceUpdated,
             Literal(datetime.now(timezone.utc))))
    assert list(mem.objects(SHOP.customer_42, SHOP.prefersFormat)) == [SHOP.paperback_format]
    assert len(list(mem.objects(SHOP.customer_42, SHOP.preferenceUpdated))) == 1
    print("Preference replaced; one current preference and one update timestamp remain")
