# ====================================================== #
# ====================================================== #

favorite = [3, 7, 9]      # React's remembered value
id = 7                    # the car that was clicked

def set_favorite(updater):             # a fake React setter
    global favorite
    favorite = updater(favorite)       # React calls YOUR function, passing the latest list

def remove_the_id(previous_favorite):
    return [fav for fav in previous_favorite if fav != id]

set_favorite(remove_the_id)
print(favorite)    # [3, 9]

# ====================================================== #
# ====================================================== #
if id in favorite:
    set_favorite(lambda previous_favorite: [fav for fav in previous_favorite if fav != id])

# ====================================================== #
# ====================================================== #
  if id in favorite:                                  # if (favorite.includes(id)) {

    def remove_the_id(previous_favorite):           # previousFavorite => {
        return [fav for fav in previous_favorite    #   return previousFavorite.filter(
                if fav != id]                       #     fav => fav !== id)
                                                    # }

    set_favorite(remove_the_id)                     # setFavorite( ...the function above... )
# ====================================================== #
# ====================================================== #
mammals = ["cat", "rat", "rabbit"]

def set_mammals(new_group):
    global mammals
    mammals = new_group            # swap in the new group

def toggle_animal(rat):
    if rat in mammals:
        rodents = [animal for animal in mammals if animal != rat]
        set_mammals(rodents)
    else:
        rodents = [*mammals, rat]
        set_mammals(rodents)

toggle_animal("rat")
print(mammals)   # ['cat', 'rabbit']          <- rat was in, so removed

toggle_animal("rat")
print(mammals)   # ['cat', 'rabbit', 'rat']   <- rat was not in, so added back

# ====================================================== #
# ====================================================== #
def build_car_cards(cars, favorite_ids, on_toggle_favorite):
    rendered_cards = []

    for car in cars:
        is_favorite = car["id"] in favorite_ids

        card = {
            "key": car["id"],
            "car": car,
            "is_favorite": is_favorite,
            "on_toggle_favorite": on_toggle_favorite,
        }
        rendered_cards.append(card)

    return {
        "class_name": "car-list",
        "children": rendered_cards,
    }
# ====================================================== #
# ====================================================== #
  def toggle_favorite(item_id, selected_ids):
    if item_id in selected_ids:
        updated_ids = [current_id for current_id in selected_ids if current_id != item_id]
    else:
        updated_ids = [*selected_ids, item_id]
    return updated_ids
# ====================================================== #
# ====================================================== #
    # ---------- Part 1: the toggle (new list every time) ----------
selected_ids = [3, 7, 9]

def toggle_item(target_id, current_ids):
    if target_id in current_ids:
        return [i for i in current_ids if i != target_id]   # remove
    return [*current_ids, target_id]                         # add

result = toggle_item(7, selected_ids)
"""
selected_ids = [3, 7, 9]    
    if 7 in current_ids:
        return [i for i in current_ids if i != 7]   # remove
    return [*current_ids, 7]  
    
x = [3, 7, 9]    
    if 7 in y:
        return [i for i in y if i != 7]   # remove
    return [*y, 7] 
"""
print(result)        # [3, 9]
print(selected_ids)  # [3, 7, 9]  <- the old list is untouched


# ---------- Part 2: how setSelectedIds(function (prevIds) {...}) works ----------
state = {"ids": [3, 7, 9]}      # pretend this is React's stored state

def set_selected_ids(updater):
    # React hands your function the latest list, and saves what you return
    state["ids"] = updater(state["ids"])

def toggle_item_react_style(target_id):
    def updater(prev_ids):                  # this is the function you pass in
        if target_id in prev_ids:
            return [i for i in prev_ids if i != target_id]
        return [*prev_ids, target_id]
    set_selected_ids(updater)

toggle_item_react_style(7)
print(state["ids"])   # [3, 9]
toggle_item_react_style(5)
print(state["ids"])   # [3, 9, 5]
toggle_item_react_style(3)
print(state["ids"])   # [9, 5]


# ---------- Part 3: the bug in example 1 ----------
ids = [3, 9]
print([ids, 5])       # [[3, 9], 5]  <- a list INSIDE a list (missing the spread)
print([*ids, 5])      # [3, 9, 5]    <- correct

# ====================================================== #
# ====================================================== #
x = [3, 7, 9]

def f(z, y):
    if z in y:
        return [i for i in y if i != z]   # remove
    return [*y, z]                         # add

w = f(7, x)

print(w)   # [3, 9]
print(x)   # [3, 7, 9]  <- the old list is untouched
# ====================================================== #
# ====================================================== #
# ---------- Part 1: the toggle (new list every time) ----------
selected_ids = [3, 7, 9]

def toggle_item(target_id, current_ids):
    if target_id in current_ids:
        return [i for i in current_ids if i != target_id]   # remove
    return [*current_ids, target_id]                         # add

result = toggle_item(7, selected_ids)
print(result)        # [3, 9]
print(selected_ids)  # [3, 7, 9]  <- the old list is untouched


# ---------- Part 2: how setSelectedIds(function (prevIds) {...}) works ----------
state = {"ids": [3, 7, 9]}      # pretend this is React's stored state

def set_selected_ids(updater):
    # React hands your function the latest list, and saves what you return
    state["ids"] = updater(state["ids"])

def toggle_item_react_style(target_id):
    def updater(prev_ids):                  # this is the function you pass in
        if target_id in prev_ids:
            return [i for i in prev_ids if i != target_id]
        return [*prev_ids, target_id]
    set_selected_ids(updater)

toggle_item_react_style(7)
print(state["ids"])   # [3, 9]
toggle_item_react_style(5)
print(state["ids"])   # [3, 9, 5]
toggle_item_react_style(3)
print(state["ids"])   # [9, 5]


# ---------- Part 3: the bug in example 1 ----------
ids = [3, 9]
print([ids, 5])       # [[3, 9], 5]  <- a list INSIDE a list (missing the spread)
print([*ids, 5])      # [3, 9, 5]    <- correct
# ====================================================== #
# ====================================================== #
