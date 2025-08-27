book_summaries_dict = {
    "1984": (
        "A dystopian story about surveillance, propaganda, and rebellion against totalitarianism. Themes: freedom, truth."
    ),
    "The Hobbit": (
        "Bilbo Baggins embarks on an adventure with dwarves to reclaim treasure. Themes: friendship, courage, magic."
    ),
    "To Kill a Mockingbird": (
        "Explores racial injustice in the Deep South. Themes: morality, childhood, empathy."
    ),
    "The Great Gatsby": (
        "A tragic story about the American dream and lost love. Themes: wealth, illusion, love."
    ),
    "Brave New World": (
        "A future where society is controlled through pleasure and conformity. Themes: freedom, individuality."
    ),
    "Harry Potter and the Sorcerer's Stone": (
        "A boy discovers he's a wizard and starts a magical journey. Themes: friendship, destiny, good vs evil."
    ),
    "The Catcher in the Rye": (
        "A teenager struggles with growing up and alienation. Themes: identity, youth."
    ),
    "The Book Thief": (
        "A girl finds solace in books during WWII. Themes: war, resilience, the power of words."
    ),
    "Fahrenheit 451": (
        "Books are banned in a dystopian future. Themes: censorship, knowledge, resistance."
    ),
    "The Lord of the Rings": (
        "A quest to destroy a powerful ring. Themes: heroism, loyalty, good vs evil."
    ),
    "Dune": (
        "Set in a desert planet, a young heir leads a rebellion for control of the spice. Themes: destiny, politics, ecology."
    ),
    "The Name of the Wind": (
        "A gifted boy grows into a legendary wizard through hardship and study. Themes: identity, magic, perseverance."
    ),
    "The Da Vinci Code": (
        "A symbologist uncovers a secret society and religious conspiracy. Themes: mystery, religion, symbolism."
    ),
    "Ender's Game": (
        "A child is trained to lead a war against aliens. Themes: war, manipulation, leadership."
    ),
    "The Alchemist": (
        "A shepherd follows his dreams to find a treasure and his destiny. Themes: fate, personal legend, spirituality."
    ),
    "The Road": (
        "A father and son survive in a post-apocalyptic wasteland. Themes: survival, hope, parenthood."
    ),
    "The Girl with the Dragon Tattoo": (
        "A journalist and hacker investigate a disappearance. Themes: crime, trauma, justice."
    ),
    "Life of Pi": (
        "A boy survives a shipwreck with a tiger. Themes: belief, survival, storytelling."
    ),
    "The Shining": (
        "A haunted hotel drives a father into madness. Themes: isolation, supernatural, family."
    ),
    "The Martian": (
        "An astronaut is stranded on Mars and must survive alone. Themes: ingenuity, isolation, science."
    ),
    "Dracula": (
        "A vampire terrorizes England while a group of people fights back. Themes: horror, superstition, sexuality."
    ),
    "Frankenstein": (
        "A scientist creates life, but faces terrible consequences. Themes: creation, ethics, alienation."
    ),
    "A Game of Thrones": (
        "Noble houses vie for control of a medieval kingdom. Themes: power, betrayal, politics."
    ),
    "The Picture of Dorian Gray": (
        "A man trades his soul for eternal youth. Themes: vanity, morality, corruption."
    ),
    "The Handmaid's Tale": (
        "A dystopian society enslaves women for reproduction. Themes: oppression, gender, resistance."
    ),
    "Slaughterhouse-Five": (
        "A soldier experiences time travel and trauma. Themes: war, free will, absurdity."
    ),
    "Cloud Atlas": (
        "Interconnected stories span centuries and reincarnations. Themes: destiny, interconnection, history."
    ),
    "The Kite Runner": (
        "A man returns to Afghanistan to redeem himself. Themes: guilt, friendship, redemption."
    ),
    "The Shadow of the Wind": (
        "A boy discovers a forgotten book and uncovers a mystery. Themes: literature, memory, identity."
    ),
    "American Gods": (
        "Gods exist because people believe in them, but faith is fading. Themes: belief, mythology, identity."
    ),
    "The Midnight Library": (
        "A woman explores alternate versions of her life. Themes: regret, choices, mental health."
    ),
    "Norwegian Wood": (
        "A man recalls his first love and emotional loss. Themes: youth, grief, depression."
    ),
    "A Man Called Ove": (
        "A grumpy old man finds new purpose through his neighbors. Themes: loneliness, friendship, second chances."
    ),
    "The Secret History": (
        "A group of students commits a murder and lives with guilt. Themes: elitism, morality, guilt."
    ),
    "The Giver": (
        "A boy in a perfect society uncovers its dark secrets. Themes: control, memory, individuality."
    ),
    "The Silent Patient": (
        "A woman murders her husband and stops speaking. Themes: trauma, psychology, mystery."
    ),
    "The Hunger Games": (
        "A girl is forced to fight to the death in a dystopian contest. Themes: survival, rebellion, sacrifice."
    ),
    "Ready Player One": (
        "A teen competes in a VR game to win a fortune. Themes: nostalgia, gaming, dystopia."
    ),
    "The Maze Runner": (
        "Teens trapped in a maze must escape and uncover the truth. Themes: survival, memory, control."
    ),
    "It": (
        "A group of children faces a shape-shifting evil. Themes: fear, childhood, unity."
    ),
}

def get_summary_by_title(title: str) -> str:
    return book_summaries_dict.get(title, "❌ Rezumatul nu a fost găsit.")
