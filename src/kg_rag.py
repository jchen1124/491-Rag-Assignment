from pubtator import resolve_gene

GENES = ["JAK1", "TP53", "BRCA1", "EGFR", "IL6", "TNF"]

if __name__ == "__main__":
    for gene in GENES:
        entity_id = resolve_gene(gene)
        print(f"{gene}: {entity_id}")