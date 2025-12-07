pop_dict = {"The Matrix":["Keaun Reeves", "Carrie-Anne Moss", "Hugo Weaving"],
            "Jack Ryan": ["John Krasinki", "Wendell Pierce", "Abbie Cornish"],
            "Harry Potter":["Daniel Ratcliffe", "Emma Watson", "Rupert Grint"],
            "Friends": ["Jennifer Aniston", "Courtney Cox", "Lisa Kudrov"],
            "The Office": ["Steve Carrell", "Ryan Wilson", "John Krasinki"]}

def get_cast(title):
    if title in pop_dict:
        return pop_dict[title]
    else:
        return []

def add_title(title, cast_list):
    pop_dict[title] = cast_list

def count_actors():
    actors = dict()
    for cast_list in pop_dict.values():
        for actor in cast_list:
            if actor in actors:
                actor += 1
            else:
                actor= 1
    return actors


#Test
print(get_cast("Friends"))
add_title("Star Wars", ["Brian Crastom", "Aaron Paul", "Anna Gunn"])
print(pop_dict)
print(count_actors())