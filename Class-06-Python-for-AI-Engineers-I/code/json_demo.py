import json
# // javascript object notation -> looks lile a dictionary in pytho

restaurants = '''{
    "restaurant_directory": {
        "metadata": {
            "currency": "Local currency",
            "rating_scale": 5,
            "last_updated": "2026-12-11"
        },
        "countries": {
            "India": {
                "continent": "Asia",
                "cities": {
                    "New Delhi": {
                        "timezone": "Asia/Kolkata",
                        "restaurants": [
                            {
                                "id": "rest-001",
                                "name": "The Great Indian Restaurant",
                                "branch": "Rohini",
                                "address": {
                                    "street": "Sector 7, Rohini",
                                    "postal_code": "110085"
                                },
                                "details": {
                                    "cuisine": ["North Indian", "Mughlai"],
                                    "rating": 4.5,
                                    "review_count": 1248,
                                    "price_range": "$$",
                                    "open_now": true
                                },
                                "contact": {
                                    "phone": "+91-11-4567-8910",
                                    "email": "reservations@greatindian.example",
                                    "instagram": "https://www.instagram.com/greatindian.example"
                                },
                                "popular_dishes": ["Butter Chicken", "Garlic Naan", "Dal Makhani"]
                            }
                        ]
                    }
                }
            },
            "Italy": {
                "continent": "Europe",
                "cities": {
                    "Rome": {
                        "timezone": "Europe/Rome",
                        "restaurants": [
                            {
                                "id": "rest-002",
                                "name": "The Italian Kitchen",
                                "branch": "Trastevere",
                                "address": {
                                    "street": "Via della Scala 42",
                                    "postal_code": "00153"
                                },
                                "details": {
                                    "cuisine": ["Italian", "Roman"],
                                    "rating": 4.7,
                                    "review_count": 2130,
                                    "price_range": "$$$",
                                    "open_now": true
                                },
                                "contact": {
                                    "phone": "+39-06-555-0142",
                                    "email": "reservations@italian-kitchen.example",
                                    "instagram": "https://www.instagram.com/italian-kitchen.example"
                                },
                                "popular_dishes": ["Carbonara", "Margherita Pizza", "Tiramisu"]
                            }
                        ]
                    }
                }
            },
            "Japan": {
                "continent": "Asia",
                "cities": {
                    "Tokyo": {
                        "timezone": "Asia/Tokyo",
                        "restaurants": [
                            {
                                "id": "rest-003",
                                "name": "The Sushi House",
                                "branch": "Shibuya",
                                "address": {
                                    "street": "Dogenzaka 3-12",
                                    "postal_code": "150-0043"
                                },
                                "details": {
                                    "cuisine": ["Japanese", "Sushi", "Omakase"],
                                    "rating": 4.9,
                                    "review_count": 3491,
                                    "price_range": "$$$$",
                                    "open_now": true
                                },
                                "contact": {
                                    "phone": "+81-3-5555-0148",
                                    "email": "bookings@sushihouse.example",
                                    "instagram": "https://www.instagram.com/sushi-house.example"
                                },
                                "popular_dishes": ["Chef's Omakase", "Salmon Nigiri", "Miso Soup"]
                            }
                        ]
                    }
                }
            },
            "Lebanon": {
                "continent": "Asia",
                "cities": {
                    "Beirut": {
                        "timezone": "Asia/Beirut",
                        "restaurants": [
                            {
                                "id": "rest-004",
                                "name": "Cedar and Olive",
                                "branch": "Downtown",
                                "address": {
                                    "street": "Martyrs' Square 18",
                                    "postal_code": "2030 6500"
                                },
                                "details": {
                                    "cuisine": ["Lebanese", "Mediterranean"],
                                    "rating": 4.6,
                                    "review_count": 1765,
                                    "price_range": "$$",
                                    "open_now": true
                                },
                                "contact": {
                                    "phone": "+961-1-555-0193",
                                    "email": "hello@cedarandolive.example",
                                    "instagram": "https://www.instagram.com/cedar-and-olive.example"
                                },
                                "popular_dishes": ["Hummus", "Shawarma", "Knafeh"]
                            }
                        ]
                    }
                }
            },
            "Mexico": {
                "continent": "North America",
                "cities": {
                    "Mexico City": {
                        "timezone": "America/Mexico_City",
                        "restaurants": [
                            {
                                "id": "rest-005",
                                "name": "Casa de Tacos",
                                "branch": "Centro Historico",
                                "address": {
                                    "street": "Avenida Juarez 120",
                                    "postal_code": "06000"
                                },
                                "details": {
                                    "cuisine": ["Mexican", "Street Food"],
                                    "rating": 4.8,
                                    "review_count": 2864,
                                    "price_range": "$",
                                    "open_now": true
                                },
                                "contact": {
                                    "phone": "+52-55-5555-0187",
                                    "email": "hola@casadetacos.example",
                                    "instagram": "https://www.instagram.com/casa-de-tacos.example"
                                },
                                "popular_dishes": ["Tacos al Pastor", "Guacamole", "Churros"]
                            }
                        ]
                    }
                }
            }
        }
    }
} '''
# there are 2 types where we load json data in python either from a file or from a string. In this case we are loading it from a string.
# while loading from a file we use json.load() and while loading from a string we use json.loads().
# to convert this json to python dictionary we use json.loads() and to convert python dictionary to json we use json.dumps().


# json.loads() parses JSON text and accepts parsing options only.
data = json.loads(restaurants)

# json.dumps() is where indentation and key sorting belong.


formatted_data = json.dumps(data, indent=2, sort_keys=True)

contact = data["restaurant_directory"]["countries"]["Japan"]["cities"]["Tokyo"]["restaurants"][0]["contact"]
print("japan restaurant contact details:", contact)
# print(formatted_data)

