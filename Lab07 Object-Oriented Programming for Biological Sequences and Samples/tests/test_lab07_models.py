import pytest
from models import DNASequence, BiologicalSample, SampleCollection

def test_sample_add_result():
    dna = DNASequence("gene1", "ATGC")
    sample = BiologicalSample("S001", "control", dna)
    sample.add_result("gene_count", 5)
    assert sample.results["gene_count"] == 5

def test_empty_collection():
    collection = SampleCollection()
    assert len(collection) == 0

def test_sample_rejects_invalid_dna():
    with pytest.raises(TypeError):
        BiologicalSample("S001", "control", "ATGC")