init python:
    def enter_location(nid):
        store.current_node = nid
        store.current_place = MAP_NODES[nid]["name"]
        revealed.add(nid)
