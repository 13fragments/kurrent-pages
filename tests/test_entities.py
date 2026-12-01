import pytest

from harness.entities import extract_entity_risk_candidates, score_entities
from harness.gold import Entity


def _person(name, variants=()):
    return Entity(
        type="person", surface=name, normalized=name, variants=tuple(variants)
    )


def test_exact_and_fuzzy_token_match():
    result = score_entities(
        [_person("Marie Dittrich")], "Protokoll von Marie Dittrich 1936"
    )
    assert result["entity_recall"] == 1.0
    # one edit per token allowed
    result = score_entities(
        [_person("Marie Dittrich")], "Protokoll von Maria Ditrich 1936"
    )
    assert result["entity_recall"] == 1.0
    # two edits in one token: no match
    result = score_entities(
        [_person("Marie Dittrich")], "Protokoll von Maria Duttrach 1936"
    )
    assert result["entity_recall"] == 0.0


def test_variant_forms_count():
    entity = _person("Elisabeth Reiss", variants=["E. Reiss"])
    assert (
        score_entities([entity], "Tagebuch der E. Reiss aus Karlsruhe")["entity_recall"]
        == 1.0
    )


def test_date_requires_exact_digits():
    date = Entity(type="date", surface="29.7.40", normalized="29.7.40")
    assert (
        score_entities([date], "Bromberg den 29. 7. 40 geschrieben")["entity_recall"]
        == 1.0
    )
    assert (
        score_entities([date], "Bromberg den 29. 7. 41 geschrieben")["entity_recall"]
        == 0.0
    )
    # digits embedded in a longer digit run must not match
    assert score_entities([date], "Nummer 129740 im Register")["entity_recall"] == 0.0


def test_date_survives_spaced_punctuation():
    date = Entity(type="date", surface="18.12.1924", normalized="18.12.1924")
    assert (
        score_entities([date], "Eger den 18 . 12 . 1924 geschrieben")["entity_recall"]
        == 1.0
    )
    assert score_entities([date], "Eger den 18 , 12 , 1924")["entity_recall"] == 1.0


def test_date_month_words_require_month_match():
    date = Entity(type="date", surface="18. Sept 1916", normalized="18. Sept 1916")
    assert (
        score_entities([date], "Karlsruhe den 18. September 1916")["entity_recall"]
        == 1.0
    )
    assert score_entities([date], "Karlsruhe den 18 Okt 1916")["entity_recall"] == 0.0
    assert score_entities([date], "Karlsruhe den 18 1916")["entity_recall"] == 0.0


def test_date_month_aliases_match():
    march = Entity(type="date", surface="03.03.1910", normalized="03.03.1910")
    assert score_entities([march], "Berlin 3. Mrz. 1910")["entity_recall"] == 1.0
    assert score_entities([march], "Berlin 3. Marz 1910")["entity_recall"] == 1.0

    january = Entity(type="date", surface="01.01.1910", normalized="01.01.1910")
    assert score_entities([january], "Wien 1. Jänner 1910")["entity_recall"] == 1.0
    assert score_entities([january], "Wien 1. Jaenner 1910")["entity_recall"] == 1.0

    july = Entity(type="date", surface="02.07.1910", normalized="02.07.1910")
    assert score_entities([july], "Bonn 2. Julii 1910")["entity_recall"] == 1.0


def test_date_roman_months_require_month_match():
    date = Entity(type="date", surface="23.III.1942", normalized="23.III.1942")
    assert score_entities([date], "Russland 23. III. 1942")["entity_recall"] == 1.0
    assert score_entities([date], "Russland 23. IV. 1942")["entity_recall"] == 0.0
    assert score_entities([date], "Russland 23 1942")["entity_recall"] == 0.0


def test_partial_dates_use_exact_digit_fallback():
    year = Entity(type="date", surface="1940", normalized="1940")
    assert score_entities([year], "im Jahre 1940")["entity_recall"] == 1.0
    assert score_entities([year], "im Jahre 1941")["entity_recall"] == 0.0

    date_range = Entity(type="date", surface="1911/12", normalized="1911/12")
    assert score_entities([date_range], "Schuljahr 1911/12")["entity_recall"] == 1.0
    assert score_entities([date_range], "Schuljahr 1911/13")["entity_recall"] == 0.0


def test_by_type_breakdown_does_not_expose_missed_target_text():
    entities = [
        _person("Otto Schröder"),
        Entity(type="place", surface="Metz", normalized="Metz"),
    ]
    result = score_entities(entities, "Brief des Otto Schröder aus dem Lazarett")
    assert result["entity_by_type"]["person"]["recall"] == 1.0
    assert result["entity_by_type"]["place"]["recall"] == 0.0
    assert "entity_missed" not in result


def test_no_entities_gives_none_recall():
    assert score_entities([], "irgendein Text")["entity_recall"] is None


def test_surface_form_counts_even_when_normalized_differs():
    date = Entity(type="date", surface="18.12.1924", normalized="1924-12-18")
    assert (
        score_entities([date], "Eger den 18.12.1924 geschrieben")["entity_recall"]
        == 1.0
    )
    person = Entity(
        type="person", surface="Frid. Wagener", normalized="Friedrich Wagener"
    )
    assert (
        score_entities([person], "Brief des Frid. Wagener hier")["entity_recall"] == 1.0
    )


def test_entity_risk_candidates_cover_names_dates_amounts_and_identifiers():
    text = "Erich Wagener schrieb am 18.12.1924 über 25 RM unter Nr. A-419."
    result = extract_entity_risk_candidates(text)
    by_kind = {kind: [] for kind in ("name_or_place", "date", "amount", "identifier")}
    for candidate in result["entity_risk_candidates"]:
        by_kind[candidate["kind"]].append(candidate["text"])
        assert text[candidate["start"] : candidate["end"]] == candidate["text"]
    assert by_kind == {
        "name_or_place": ["Erich Wagener"],
        "date": ["18.12.1924"],
        "amount": ["25 RM"],
        "identifier": ["Nr. A-419"],
    }


def test_amount_candidates_cover_historical_currency_forms():
    text = "25,- RM; 1.200 RM; RM 25; 25 fl.; 20/10/25 K; 25 fs"
    candidates = extract_entity_risk_candidates(text)["entity_risk_candidates"]
    assert [item["text"] for item in candidates if item["kind"] == "amount"] == [
        "25,- RM",
        "1.200 RM",
        "RM 25",
        "25 fl.",
        "20/10/25 K",
        "25 fs",
    ]
    assert not [item for item in candidates if item["kind"] == "date"]


def test_one_token_name_reaches_entity_risk_review():
    candidates = extract_entity_risk_candidates("geschrieben von Solingen")
    assert [
        (item["kind"], item["text"]) for item in candidates["entity_risk_candidates"]
    ] == [("name_or_place", "Solingen")]

    lowercase = extract_entity_risk_candidates("Nach solingen")[
        "entity_risk_candidates"
    ]
    assert ("name_or_place", "solingen") in [
        (item["kind"], item["text"]) for item in lowercase
    ]


def test_date_candidate_grammar_covers_benchmark_forms():
    text = "1940; 1911/12; 23.III.1942; 1. Jänner 1895; 2. Julii 1910; 22. Januar"
    candidates = extract_entity_risk_candidates(text)["entity_risk_candidates"]
    assert [item["text"] for item in candidates if item["kind"] == "date"] == [
        "1940",
        "1911/12",
        "23.III.1942",
        "1. Jänner 1895",
        "2. Julii 1910",
        "22. Januar",
    ]


def test_name_candidates_support_case_unicode_initials_and_context():
    text = "E. Wagener aus BERLIN sprach mit Émile. Danach reiste er nach solingen."
    candidates = extract_entity_risk_candidates(text)["entity_risk_candidates"]
    names = [item["text"] for item in candidates if item["kind"] == "name_or_place"]
    assert "E. Wagener" in names
    assert "BERLIN" in names
    assert "Émile" in names
    assert "solingen" in names


def test_name_candidates_stop_at_sentence_boundaries():
    candidates = extract_entity_risk_candidates("Hans Müller. Dieser Brief")
    names = [item["text"] for item in candidates["entity_risk_candidates"]]
    assert names == ["Hans Müller", "Dieser Brief"]


def test_name_candidates_split_comma_and_semicolon_lists():
    text = "Hans Müller, Karl Schmidt; Berlin, Hamburg, München"
    candidates = extract_entity_risk_candidates(text)["entity_risk_candidates"]
    names = [item["text"] for item in candidates if item["kind"] == "name_or_place"]
    assert names == ["Hans Müller", "Karl Schmidt", "Berlin", "Hamburg", "München"]


def test_name_candidates_keep_titles_and_abbreviations_together_without_nested_names():
    text = "Dr. Hans Müller traf Fr. Xav. Jetz in St. Peter."
    candidates = extract_entity_risk_candidates(text)["entity_risk_candidates"]
    names = [item["text"] for item in candidates if item["kind"] == "name_or_place"]
    assert names == ["Dr. Hans Müller", "Fr. Xav. Jetz", "St. Peter"]


def test_same_kind_contained_candidates_are_suppressed():
    candidates = extract_entity_risk_candidates("Hans Müller aus BERLIN")[
        "entity_risk_candidates"
    ]
    names = [item["text"] for item in candidates if item["kind"] == "name_or_place"]
    assert names == ["Hans Müller", "BERLIN"]


# Historical month forms (§10 2026-10-17). Failure modes, written before the code:
# D1 A historical German or Latin form is not read as its month: the date falls back to
#    digits, and a correct modern transcription ("10. September 1812") misses.
# D2 A numeral form (7ber, 8bre, 9bris, Xber, 10br.: the old Roman count, September to
#    December) is read as its digit, so 13 7ber 1812 matches 13.7.1812 (July).
# D3 An abbreviation with an apostrophe ("Sep'") stops matching.
# D4 A new form matches another month, or turns a word without day and year into a date.
# D5 The Germanic month names of some 20th-century letters (Hornung, Scheiding,
#    Julmond, ...) are not read.


def _date(surface: str) -> Entity:
    return Entity(type="date", surface=surface, normalized=surface)


def _recall(surface: str, hypothesis: str) -> float:
    return score_entities([_date(surface)], hypothesis)["entity_recall"]


@pytest.mark.parametrize(
    ("surface", "modern"),
    [
        ("10 Septem 1812", "10. September 1812"),  # D1
        ("13. Septbr. 1812", "13.09.1812"),
        ("5 Augusti 1812", "5. August 1812"),
        ("3 Octobris 1812", "3. Oktober 1812"),
        ("1 Decembr. 1812", "1. Dezember 1812"),
        ("2 Febr. 1813", "2. Februar 1813"),
        ("9 Martii 1813", "9.3.1813"),
        ("13ten Julij 1812", "13. Juli 1812"),  # "-ij" spelling of the Latin "-ii"
        ("2 Maij 1813", "2.5.1813"),
        ("13ten Septr. 1812", "13. September 1812"),  # "-r" abbreviations
        ("1 Octr. 1812", "1.10.1812"),
        ("13 7ber 1812", "13. September 1812"),  # D2
        ("13 7bris 1812", "13.9.1812"),
        ("4 8bre 1812", "4. Oktober 1812"),
        ("6 9br. 1812", "6. November 1812"),
        ("24 Xbris 1812", "24. Dezember 1812"),
        ("13 Sep' 1812", "13. September 1812"),  # D3
        ("12. Hornung 1942", "12.2.1942"),  # D5
        ("3. Scheiding 1940", "3. September 1940"),
        ("1. Julmond 1941", "1.12.1941"),
    ],
)
def test_historical_month_forms_match_modern_dates(surface, modern):
    assert _recall(surface, f"geschrieben {modern} abends") == 1.0
    assert _recall(modern, f"geschrieben {surface} abends") == 1.0


def test_numeral_month_forms_are_not_their_digit():
    assert _recall("13 7ber 1812", "am 13.7.1812") == 0.0  # D2
    assert _recall("24 Xbris 1812", "am 24.10.1812") == 0.0


def test_new_month_forms_do_not_widen_matches():
    assert _recall("13. Septbr. 1812", "am 13. Okt. 1812") == 0.0  # D4
    assert _recall("12. Hornung 1942", "am 12. März 1942") == 0.0
    assert _recall("1942", "Herr Hornung kam 1942") == 1.0
    assert _recall("12. Hornung 1942", "Herr Hornung kam 1942") == 0.0


# Partial date keys without a year or without a day (draft §10). Failure modes,
# written before the code:
# P1 A day+month or month+year label (including historical German ordinal suffixes
#    such as "11ten", "3.ten", "26.sten", "7te" and historical month forms in
#    _HISTORICAL_MONTHS) fails to match itself or its canonical equivalent.
# P2 Asymmetry breaks: a partial label ("31. Juli" or "Juli 1914") fails to match a
#    full-date hypothesis ("31. Juli 1914"), or a full-date label falsely matches a
#    partial hypothesis ("31. Juli").
# P3 A wrong day, month, or year matches (or a numeral month like "7ber" matches July).
# P4 Non-adjacent words dropped between the two date parts allow false matches
#    ("Juli kam er 1914" matching "Juli 1914", or "Dez.heft 1880" matching "Dezember 1880").
# P5 Roman-numeral month letters cause false hits on German abbreviations and symbols
#    ("5 v. H.", "4 x 5", "1 i. J.", "v. 1914").
# P6 Two-digit numbers after a month word are misread as 2-digit years, colliding with
#    month-first days ("Nov. 12.", "Nov. 26") or prose quantities ("Mai 15 Mark").
# P7 Digits embedded in longer numbers ("131. Juli", "005. Juli", "Juli 19145",
#    "Juli 1914ten") or out-of-range days/years ("0. Juli", "32. Juli", "Juli 0014")
#    produce spurious partial keys.
# P8 Multi-part labels such as date ranges ("1.sten bis 5. Juny", "November-December 1887")
#    or Roman-year full dates ("1 Sept. MDCCLXV") silently drop the other part and match
#    an incomplete or wrong hypothesis.
# P9 Month-only labels ("Juli") become reachable, or numeric "31.7." widens to month words.
# P10 Dates that already matched via full-date or digit fallback change keys or regress.


@pytest.mark.parametrize(
    ("form_a", "form_b"),
    [
        ("31. Juli", "31. Jul."),  # P1
        ("26. Januar", "26 . Januar"),
        ("05. Juli", "5. Juli"),
        ("11ten December", "11. Dezember"),
        ("3.ten Novbr.", "3. November"),
        ("1sten Februar", "1. Februar"),
        ("26.sten December", "26. Dezember"),
        ("7te August", "7. August"),
        ("11.te Maii", "11. Mai"),
        ("22. Maii", "22. Mai"),
        ("4. Junii", "4. Juni"),
        ("20. Septbr", "20. September"),
        ("13 Sep'", "13. September"),
        ("13. 7ber", "13. September"),
        ("10ten 7bris", "10. September"),
        ("24 Xbris", "24. Dezember"),
        ("1. Jänner", "1. Januar"),
        ("12. Mertz", "12. März"),
        ("12. Hornung", "12. Februar"),
        ("3. Scheiding", "3. September"),
        ("1. Julmond", "1. Dezember"),
    ],
)
def test_day_month_labels_match_modern_ordinal_and_historical_forms(form_a, form_b):
    assert _recall(form_a, f"geschrieben am {form_b} abends") == 1.0
    assert _recall(form_b, f"geschrieben am {form_a} abends") == 1.0


@pytest.mark.parametrize(
    ("form_a", "form_b"),
    [
        ("Januar 1887", "Jan. 1887"),  # P1
        ("August 1863", "Aug. 1863"),
        ("März 1895", "Maerz 1895"),
        ("Jänner 1895", "Januar 1895"),
        ("Maii 1813", "Mai 1813"),
        ("7ber 1812", "September 1812"),
        ("Xber 1812", "Dezember 1812"),
        ("Hornung 1942", "Februar 1942"),
        ("Julmond 1941", "Dezember 1941"),
    ],
)
def test_month_year_labels_match_modern_and_historical_forms(form_a, form_b):
    assert _recall(form_a, f"im {form_b} geschrieben") == 1.0
    assert _recall(form_b, f"im {form_a} geschrieben") == 1.0


def test_partial_label_matches_full_hypothesis_but_not_reverse():
    assert _recall("31. Juli", "am 31. Juli 1914") == 1.0  # P2
    assert _recall("31. Juli", "am 31. Jul. 1914") == 1.0
    assert _recall("31. Juli", "am 31ten Juli 1914") == 1.0
    assert _recall("Juli 1914", "am 31. Juli 1914") == 1.0
    assert _recall("31. Juli 1914", "am 31. Juli") == 0.0
    assert _recall("31. Juli 1914", "im Juli 1914") == 0.0
    assert _recall("Juli 1914", "im Jahre 1914") == 0.0


def test_partial_dates_reject_mismatched_components():
    assert _recall("31. Juli", "am 30. Juli") == 0.0  # P3
    assert _recall("31. Juli", "am 31. Juni") == 0.0
    assert _recall("1. Juli", "am 11. Juli") == 0.0
    assert _recall("Juli 1914", "im Juli 1915") == 0.0
    assert _recall("Juli 1914", "im Juni 1914") == 0.0
    assert _recall("13. 7ber", "am 13. Juli") == 0.0
    assert _recall("Xber 1812", "im Oktober 1812") == 0.0


def test_partial_dates_require_adjacent_tokens():
    assert _recall("Juli 1914", "Juli kam er 1914") == 0.0  # P4
    assert _recall("Februar 1942", "Herr Hornung kam 1942") == 0.0
    assert _recall("31. Juli", "31. kam Juli") == 0.0
    assert _recall("31. Juli", "31. Tag im Juli") == 0.0
    assert _recall("3. Juli", "3.test Juli") == 0.0
    assert _recall("Dezember 1880", "Dez.heft 1880") == 0.0


def test_partial_dates_reject_roman_month_letters():
    assert _recall("5. Mai", "5 v. H.") == 0.0  # P5
    assert _recall("5. Mai", "am 5 v. M.") == 0.0
    assert _recall("4. Oktober", "Format 4 x 5") == 0.0
    assert _recall("1. Januar", "am 1 i. J.") == 0.0
    assert _recall("Mai 1914", "Brief v. 1914") == 0.0
    assert _recall("Mai 1914", "Band V 1914") == 0.0
    assert _recall("23. März", "am 23. III.") == 0.0
    assert _recall("23. III.", "am 23. III.") == 0.0
    assert _recall("23. III.", "am 23. März") == 0.0


def test_month_year_rejects_two_digit_years_and_month_first_days():
    assert _recall("Nov. 12.", "Nov. 12. habe ich") == 0.0  # P6
    assert _recall("Nov. 26", "Nov. 26 schreibe ich") == 0.0
    assert _recall("Mai 1915", "im Mai 15 Mark") == 0.0
    assert _recall("Juli 14", "im Juli 14") == 0.0


def test_partial_dates_reject_embedded_digits_and_invalid_bounds():
    assert _recall("31. Juli", "am 131. Juli") == 0.0  # P7
    assert _recall("31. Juli", "am 1931. Juli") == 0.0
    assert _recall("31. Juli", "am 031. Juli") == 0.0
    assert _recall("5. Juli", "am 005. Juli") == 0.0
    assert _recall("5. Juli", "am 105. Juli") == 0.0
    assert _recall("0. Juli", "am 0. Juli") == 0.0
    assert _recall("32. Juli", "am 32. Juli") == 0.0
    assert _recall("Juli 1914", "im Juli 19145") == 0.0
    assert _recall("Juli 1914", "im Juli 19140") == 0.0
    assert _recall("Juli 1914", "im Juli 1914ten") == 0.0
    assert _recall("Juli 0014", "im Juli 0014") == 0.0


def test_multi_part_labels_do_not_collapse_to_partial_keys():
    assert _recall("1.sten bis 5. Juny", "am 5. Juni") == 0.0  # P8
    assert _recall("28ten July bis zum 1. August", "am 28. Juli") == 0.0
    assert _recall("November–December 1887", "im Dezember 1887") == 0.0
    assert _recall("1 Sept. MDCCLXV", "am 1. September 1999") == 0.0
    assert _recall("1 Sept. MDCCLXV", "am 1. Sept. MDCCLXVI") == 0.0


def test_month_only_and_numeric_day_month_stay_scoped():
    assert _recall("Juli", "am 31. Juli") == 0.0  # P9
    assert _recall("Juli", "im Juli 1914") == 0.0
    assert _recall("Juli", "im Juli") == 0.0
    assert _recall("31.7.", "am 31. 7.") == 1.0
    assert _recall("31.7.", "am 31. Juli") == 0.0
    assert _recall("31.7.", "am 31.8.") == 0.0


def test_existing_full_and_fallback_date_forms_keep_behavior():
    assert _recall("den 27 Februar 1888", "am 27.2.1888") == 1.0  # P10
    assert _recall("den 27 Februar 1888", "am 27.2.1889") == 0.0
    assert _recall("d. 16. Juni 44", "16.6.44") == 1.0
    assert _recall("14to di Febr., 1762", "14.2.1762") == 1.0
    assert _recall("14to di Febr., 1762", "4.2.1762") == 0.0
    assert _recall("30stenSeptbr.", "am 30stenSeptbr.") == 1.0
    assert _recall("30stenSeptbr.", "am 30.") == 1.0
    assert _recall("30stenSeptbr.", "am 31. September") == 0.0
    assert _recall("12ten Novembers", "am 12ten Novembers") == 1.0


# §10 2026-12-01: punctuation at a token edge is not part of a person or place name.


def _place(name):
    return Entity(type="place", surface=name, normalized=name)


@pytest.mark.parametrize("mark", [",", ".", ";", ":", "!", "?"])
def test_trailing_punctuation_does_not_use_the_edit_budget(mark):
    text = f"Brief an Herrn Müler{mark} Lehrer"
    assert score_entities([_person("Müller")], text)["entity_recall"] == 1.0


@pytest.mark.parametrize("wrapped", ["(Ulm)", "„Ulm“", "»Ulm«", "(Ulm,", '"Ulm."'])
def test_brackets_and_quotes_around_a_name_do_not_block_a_match(wrapped):
    assert score_entities([_place("Ulm")], f"geboren in {wrapped} 1871")["entity_recall"] == 1.0


def test_free_standing_comma_does_not_split_a_two_token_name():
    entity = _person("Johann Müller")
    assert score_entities([entity], "an Johann , Müller gesandt")["entity_recall"] == 1.0
    # The Virgel is not edge punctuation: it still separates the tokens.
    assert score_entities([entity], "an Johann / Müller gesandt")["entity_recall"] == 0.0


def test_punctuation_only_tokens_never_match_a_name_token():
    # Before the rule, "A" matched "." at distance 1.
    assert score_entities([_person("A")], "Er kam . Dann ging er")["entity_recall"] == 0.0


@pytest.mark.parametrize("text", ["Herrn Mülr, Lehrer", "Herrn „Mülr“ Lehrer"])
def test_two_edit_misread_stays_missed_with_punctuation(text):
    assert score_entities([_person("Müller")], text)["entity_recall"] == 0.0


def test_punctuation_inside_a_token_still_counts():
    assert score_entities([_person("Müller")], "Herrn Mü.l-ler, Lehrer")["entity_recall"] == 0.0


def test_filler_stroke_at_a_name_edge_does_not_block_a_match():
    # A label keyed with its line-end filler stroke must match the running text, where
    # the line-end rule drops the stroke (§4 step 2), and the reverse.
    assert score_entities([_person("Anna Becker.-")], "Gruß\nAnna Becker.-\nLeipzig")["entity_recall"] == 1.0
    assert score_entities([_person("Anna Becker")], "an Anna Becker.- in Leipzig")["entity_recall"] == 1.0
