from emergency_system import PatientRequest, TriageHeapHashSystem

def run_tests() -> None:
    s = TriageHeapHashSystem()
    assert s.treat_next() is None and s.lookup_fin("FIN000") == []
    r1 = PatientRequest("FIN001", 5, 100, "Bas agrisi")
    s.admit_request(r1)
    assert s.treat_next() == r1 and len(s.lookup_fin("FIN001")) == 1
    s2 = TriageHeapHashSystem()
    a = PatientRequest("FIN002", 8, 200, "T1")
    b = PatientRequest("FIN002", 8, 150, "T2")
    s2.admit_request(a); s2.admit_request(b)
    assert s2.treat_next() == b and s2.treat_next() == a and len(s2.lookup_fin("FIN002")) == 2
    s3 = TriageHeapHashSystem()
    s3.admit_request(PatientRequest("FIN003", 0, 1, "Y"))
    s3.admit_request(PatientRequest("FIN004", 10, 2, "K"))
    assert s3.treat_next().fin == "FIN004" and s3.treat_next().fin == "FIN003"
    try:
        s3.admit_request(PatientRequest("FIN005", -1, 3, "Err"))
        raise AssertionError("Expected ValueError")
    except ValueError:
        pass
    sa = TriageHeapHashSystem()
    for p in range(1, 11): sa.admit_request(PatientRequest(f"A{p}", p, p, "T"))
    assert [sa.treat_next().priority for _ in range(10)] == list(range(10, 0, -1))
    sd = TriageHeapHashSystem()
    for p in range(10, 0, -1): sd.admit_request(PatientRequest(f"D{p}", p, 20 - p, "T"))
    assert [sd.treat_next().priority for _ in range(10)] == list(range(10, 0, -1))
    print("OK: all tests passed")

if __name__ == "__main__":
    run_tests()
