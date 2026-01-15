def build_voter_map(registry_list):
    return {entry['voter_id']: entry['precinct'] for entry in registry_list}

def audit_turnout(voter_map, cast_ballots):
    registry_ids = set(voter_map.keys())
    cast_ids = set(cast_ballots)
    did_not_vote = registry_ids - cast_ids
    invalid_ballots = cast_ids - registry_ids
    return did_not_vote, invalid_ballots

def format_abstentions(voter_map, non_voter_set):
    return sorted([
        f"NO VOTE: ID #{voter_id} (Precinct: {voter_map[voter_id]})"
        for voter_id in non_voter_set
    ])

registry = [
    {'voter_id': 1001, 'precinct': "North District"},
    {'voter_id': 1002, 'precinct': "South District"},
    {'voter_id': 1003, 'precinct': "West District"}
]

ballots = [1001, 1003, 5555]

voter_map = build_voter_map(registry)
did_not_vote, invalid_ballots = audit_turnout(voter_map, ballots)
report = format_abstentions(voter_map, did_not_vote)

print("Did Not Vote:", did_not_vote)
print("Invalid Ballots:", invalid_ballots)
print("Report:", report)
