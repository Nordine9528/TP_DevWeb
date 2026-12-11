from pokedex.schemas import SearchPkms_Params


def sql_query_build_for_search_pkm(params : SearchPkms_Params):
    name = params.name
    type = params.type
    min_height = params.min_height
    max_height = params.max_height
    min_weight = params.min_weight
    max_weight = params.max_weight

    list_of_critere_tuples = []

    if name:
        critere_name = ("name_fr LIKE ?", f"%{name}%")
        list_of_critere_tuples.append(critere_name)
    if type:
        critere_type = (
            "EXISTS (SELECT 1 FROM json_each(pokemon.types) WHERE value = ? COLLATE NOCASE)",#collate on ignore le uppercase ou lower
            type
        )
        list_of_critere_tuples.append(critere_type)

    if min_height is not None:
        critere_height_min = ("height >= ?", min_height)
        list_of_critere_tuples.append(critere_height_min)
    if max_height is not None:
        critere_height_max = ("height <= ?", max_height)
        list_of_critere_tuples.append(critere_height_max)

    if min_weight is not None:
        critere_weight_min = ("weight >= ?", min_weight*1000)
        list_of_critere_tuples.append(critere_weight_min)
    if max_weight is not None:
        critere_weight_max = ("weight <= ?", max_weight*1000)
        list_of_critere_tuples.append(critere_weight_max)

    requete = "SELECT * FROM pokemon"
    if list_of_critere_tuples:
        requete += " WHERE " + " AND ".join(c[0] for c in list_of_critere_tuples)
    requete += " ORDER BY number"

    return requete, list_of_critere_tuples


def id_from_url(url: str):
    return int(url.rstrip("/").split("/")[-1])

def extract_pairs(node: dict):
    from_id = id_from_url(node["species"]["url"])
    pairs = []

    for node in node["evolves_to"]:
        to_id = id_from_url(node["species"]["url"])
        if from_id <= 151 and to_id <= 151:      #1ere gen only
            pairs.append((from_id, to_id))
        pairs += extract_pairs(node)

    return pairs


def get_fr_name(names: list[dict]) -> str:
    name_fr = ""
    for n in names:
        if n["language"]["name"] == "fr":
            return n["name"]
        else:
            pass
    return name_fr