"""SC pool quality fix (Amir 2026-12-14, "A: both fixes").

1. Seed order: curated list seeds and reciprocator seeds alternate, list first.
   The 100 reads/hour limit stops a run after a few seeds; with reciprocators
   first, 12-12..12-14 drew 374/374 candidates from reciprocator seeds (40% of
   opened ones rejected) and the curated list (10% rejected) was never reached.
2. Track genre gate: skip a candidate when at least half of their recent tracks
   carry an off-scene primary genre (house, ambient, drum & bass, pop, EDM,
   trance...). Acid house, tech house, techno trance and synth pop stay allowed.
   Rejects since 11-15: house 136 of 273.
"""
import scene_intelligence.sc_engagement as sc


def _tracker(*follows):
    return {"follows": list(follows), "permanently_unfollowed": []}


def _f(uid, followers=200):
    return {"user_id": uid, "followed_back": True, "followers": followers}


# ---- 1. seed order --------------------------------------------------------

def test_seeds_alternate_list_and_reciprocators(monkeypatch):
    monkeypatch.setattr(sc, "DISCOVERY_SEEDS",
                        [{"user_id": "L1"}, {"user_id": "L2"}, {"user_id": "L3"}])
    t = _tracker(_f("r1", 100), _f("r2", 150), _f("r3", 180))
    seeds, n_recip = sc._assemble_seeds(t, si_queue=[], limit=6)
    assert [s["user_id"] for s in seeds] == ["L1", "r1", "L2", "r2", "L3", "r3"]
    assert n_recip == 3


def test_first_few_seeds_always_include_a_list_seed(monkeypatch):
    """A run that only gets 2 seeds before the rate stop crawls one of each."""
    monkeypatch.setattr(sc, "DISCOVERY_SEEDS", [{"user_id": "L1"}, {"user_id": "L2"}])
    t = _tracker(*[_f(str(i), 100 + i) for i in range(40)])
    seeds, _ = sc._assemble_seeds(t, si_queue=[], limit=55)
    first2 = [s["user_id"] for s in seeds[:2]]
    assert first2[0] == "L1" and first2[1] in {str(i) for i in range(40)}


def test_reciprocators_fill_when_list_runs_out(monkeypatch):
    monkeypatch.setattr(sc, "DISCOVERY_SEEDS", [{"user_id": "L1"}])
    t = _tracker(_f("r1", 100), _f("r2", 150), _f("r3", 180))
    seeds, _ = sc._assemble_seeds(t, si_queue=[], limit=4)
    assert [s["user_id"] for s in seeds] == ["L1", "r1", "r2", "r3"]


# ---- 2. track genre gate --------------------------------------------------

def _tr(genre):
    return {"genre": genre, "tag_list": "electronic"}


def test_mostly_house_tracks_are_offscene():
    assert sc._tracks_mostly_offscene([_tr("Deep House"), _tr("House"), _tr("Techno")])


def test_half_offscene_counts_as_offscene():
    assert sc._tracks_mostly_offscene([_tr("Progressive House"), _tr("Electro")])


def test_on_scene_majority_passes():
    assert not sc._tracks_mostly_offscene([_tr("Ambient"), _tr("Dark Disco"), _tr("EBM")])


def test_allowed_house_and_trance_variants_pass():
    tracks = [_tr("Acid House"), _tr("Tech House"), _tr("Techno Trance"), _tr("Synth-pop")]
    assert not sc._tracks_mostly_offscene(tracks)


def test_offscene_variants_from_the_reject_log():
    for g in ("Drum & Bass", "drum and bass", "DnB", "Jungle", "Ambient", "Pop",
              "Dance & EDM", "Trance", "Psytrance", "Hip-hop & Rap", "Melodic House & Techno",
              "Hard Dance", "Dubstep"):
        assert sc._tracks_mostly_offscene([_tr(g)]), g


def test_word_boundary_keeps_lookalikes_on_scene():
    # "popcorn" is not pop, "rapture" is not rap, "household" is not house.
    assert not sc._tracks_mostly_offscene([_tr("popcorn electro"), _tr("Rapture"), _tr("household noise")])


def test_no_genre_info_is_not_offscene():
    assert not sc._tracks_mostly_offscene([{"genre": ""}, {"genre": None}, {}])
    assert not sc._tracks_mostly_offscene([])
