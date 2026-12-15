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
# Here is how a setter like set_favorite could work internally. It's not React's real code, but the idea is the same.
favorite = [3, 7, 9]

def set_favorite(new_thing):
    global favorite
    if callable(new_thing):                  # did you give me a function?
        favorite = new_thing(favorite)       # yes: call it with the latest list, save the result
    else:
        favorite = new_thing                 # no: it's a plain value, just save it

# callable(x) means "is x a function?". It's how the setter handles both ways of calling it:
set_favorite([1, 2])                              # plain value: saved directly
set_favorite(lambda prev: [fav for fav in prev if fav != 7])   # function: called with the old list
"""
In JSX, setFavorite([1, 2]) and setFavorite(previous => ...) both work for the same reason.
The fuller version, including the re-render
This one also shows why state exists at all: React keeps the value in a place outside App, and re-runs App every time you set it.
"""
memory = {}                                   # React's private storage, outside App

def use_state(initial_value):
    if "favorite" not in memory:              # first render only: store the starting value
        memory["favorite"] = initial_value

    def set_favorite(new_thing):
        if callable(new_thing):
            memory["favorite"] = new_thing(memory["favorite"])
        else:
            memory["favorite"] = new_thing
        app()                                 # re-run App so the screen updates

    return memory["favorite"], set_favorite   # the two things you catch with [favorite, setFavorite]


def app():                                    # this is your App component
    favorite, set_favorite = use_state([])    # runs on EVERY render
    print("screen:", favorite)

    def toggle_favorite(id):
        if id in favorite:
            set_favorite(lambda prev: [fav for fav in prev if fav != id])
        else:
            set_favorite(lambda prev: [*prev, id])

    memory["toggle"] = toggle_favorite        # the buttons always get the newest version


def click(id):                                # pretend a user clicked a car's button
    memory["toggle"](id)


app()        # screen: []
click(7)     # screen: [7]
click(3)     # screen: [7, 3]
click(7)     # screen: [3]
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
class_name = "favorite-btn active" if is_favorite else "favorite-btn"
# ====================================================== #
# ====================================================== #
"""
function App() {
  // a state to hold a list of IDs for favorite cars, starts out as an empty list
  const [favorite, setFavorite] = useState([]);

  // removes the ID if it is already in the list, or adds it if it is not.
  const toggleFavorite = (id) => {
    if (favorite.includes(id)) {
      setFavorite(previousFavorite => {
        return previousFavorite.filter(fav => fav !== id)
      })
    } else {
      setFavorite(previousFavorite => [...previousFavorite, id])
    }
  }
"""
# note: pseudocode ahead!
def app():
    favorite, setFavorite = useState([])       # catch the two things React hands back

def toggleFavorite(id):
    if id in favorite:
        setFavorite(previousFavorite) # previousFavorite is a function passed inside of the paranthesis
            return previousFavorite.filter(fav !== id)
else:
setFavorite(previousFavorite(*previousFavorite, id))

# second attempt, more realistic python syntax, less pseudo-codey
def App():
    favorite, setFavorite = useState([])       # catch the two things React hands back

    def toggleFavorite(id):
        if id in favorite:

            def removeId(previousFavorite):    # a NEW function: previousFavorite is its input slot
                return [fav for fav in previousFavorite if fav != id]

            setFavorite(removeId)              # pass the function itself, no ()

        else:
            setFavorite(lambda previousFavorite: [*previousFavorite, id])
