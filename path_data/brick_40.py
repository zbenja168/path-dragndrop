BRICK = {
    "brick_num": 40,
    "brick_title": "Histology of Epithelial Tissue (2 of 2)",
    "games": [
        {
            "slug": "gland_classification",
            "images": {"Serous": "pic_img/fig-path-40-02-b.jpg", "Mucous": "pic_img/fig-path-40-02.jpg", "Mixed seromucous": "pic_img/fig-path-37-01-b.jpg"},
            "title": "Classifying Exocrine Glands",
            "subtitle": "Match each gland category to its classification axis, defining feature and example",
            "categories": ["Classification axis", "Defining feature", "Example"],
            "data": {
                "Serous": {
                    "Classification axis": "Type of product secreted",
                    "Defining feature": "Watery, protein-rich fluid; basophilic RER-rich cytoplasm",
                    "Example": "Parotid gland, exocrine pancreas, lacrimal gland"
                },
                "Mucous": {
                    "Classification axis": "Type of product secreted",
                    "Defining feature": "Mucin; clear cytoplasm with flattened peripheral nuclei",
                    "Example": "Glands of the eyelids and cervix"
                },
                "Mixed seromucous": {
                    "Classification axis": "Type of product secreted",
                    "Defining feature": "Secretes both proteins and mucus",
                    "Example": "Submandibular and sublingual glands"
                },
                "Eccrine (merocrine)": {
                    "Classification axis": "How the product is released",
                    "Defining feature": "Release solely by exocytosis of vesicles",
                    "Example": "Salivary glands and body-cooling sweat glands"
                },
                "Apocrine": {
                    "Classification axis": "How the product is released",
                    "Defining feature": "Product released with a portion of apical cytoplasm",
                    "Example": "Mammary glands and armpit sweat glands"
                },
                "Holocrine": {
                    "Classification axis": "How the product is released",
                    "Defining feature": "Whole cell dies and becomes part of the secretion",
                    "Example": "Sebaceous glands of the skin"
                }
            }
        },
        {
            "slug": "exocrine_gland_products",
            "images": {"Sebaceous gland": "pic_img/fig-path-37-01.jpg"},
            "title": "Familiar Exocrine Glands",
            "subtitle": "Match each exocrine gland to its location, secreted product and function",
            "categories": ["Location", "Secreted product", "Function"],
            "data": {
                "Eccrine sweat gland": {
                    "Location": "Skin",
                    "Secreted product": "Sweat",
                    "Function": "Body cooling"
                },
                "Sebaceous gland": {
                    "Location": "Skin, associated with hair follicles",
                    "Secreted product": "Sebum",
                    "Function": "Skin lubrication and waterproofing"
                },
                "Mammary gland": {
                    "Location": "Breast",
                    "Secreted product": "Milk",
                    "Function": "Infant nutrition"
                },
                "Gastric glands": {
                    "Location": "Stomach",
                    "Secreted product": "Pepsinogen, chymosin, hydrochloric acid",
                    "Function": "Digestion (gastric)"
                },
                "Hepatocytes": {
                    "Location": "Liver",
                    "Secreted product": "Bile",
                    "Function": "Digestion (biliary)"
                },
                "Exocrine pancreas": {
                    "Location": "Pancreas",
                    "Secreted product": "Lipase, trypsinogen, amylase",
                    "Function": "Digestion (pancreatic enzymes)"
                }
            }
        },
        {
            "slug": "intercellular_junctions",
            "title": "The Five Epithelial Junctions",
            "subtitle": "Match each junction to its job, key proteins and what it links to",
            "categories": ["Main job", "Key proteins", "Linked to", "Highlighted setting"],
            "data": {
                "Belt desmosome (zonula adherens)": {
                    "Main job": "Binds cells together; resists shearing forces",
                    "Key proteins": "Cadherins (E-cadherin) bound to catenins",
                    "Linked to": "Actin filaments via actin-binding proteins",
                    "Highlighted setting": "GI tract as food moves through"
                },
                "Spot desmosome (macula adherens)": {
                    "Main job": "Strong disk-shaped cell-to-cell adhesive plaques",
                    "Key proteins": "Desmoglein and desmocollin (cadherin family)",
                    "Linked to": "Intermediate filaments (cytokeratins)",
                    "Highlighted setting": "Bladder, tissue that needs strength"
                },
                "Hemidesmosome": {
                    "Main job": "Attaches epithelial cells to the basement membrane",
                    "Key proteins": "Integrins",
                    "Linked to": "Laminin in the lamina lucida",
                    "Highlighted setting": "Dermal-epidermal junction of the skin"
                },
                "Gap junction": {
                    "Main job": "Direct cell-to-cell communication",
                    "Key proteins": "Connexins forming a connexon",
                    "Linked to": "Cytoplasm of the neighboring cell",
                    "Highlighted setting": "Cardiac muscle coordinating each heartbeat"
                },
                "Tight junction (zonula occludens)": {
                    "Main job": "Seals intercellular space; maintains cell polarity",
                    "Key proteins": "Claudins and occludins",
                    "Linked to": "Actin via zonula occludens proteins",
                    "Highlighted setting": "Renal tubular and GI transport epithelium"
                }
            }
        },
        {
            "slug": "clinical_correlations",
            "images": {"Pemphigus vulgaris": "pic_img/msk-47-027.jpg", "Bullous pemphigoid": "pic_img/msk-47-028.jpg", "Lobular carcinoma of the breast": "pic_img/fig-path-42-06.jpg"},
            "title": "Glands and Junctions in Disease",
            "subtitle": "Match each condition to the structure involved, the mechanism and a key feature",
            "categories": ["Structure involved", "Mechanism", "Key feature"],
            "data": {
                "Pemphigus vulgaris": {
                    "Structure involved": "Spot desmosomes",
                    "Mechanism": "Antibodies against desmoglein",
                    "Key feature": "Blistering skin disease of middle-aged and older adults"
                },
                "Bullous pemphigoid": {
                    "Structure involved": "Hemidesmosomes",
                    "Mechanism": "Autoantibodies bind a hemidesmosome component",
                    "Key feature": "Antibodies at the dermal-epidermal junction on immunofluorescence"
                },
                "Lobular carcinoma of the breast": {
                    "Structure involved": "Belt desmosomes (adherens junctions)",
                    "Mechanism": "Loss of E-cadherin",
                    "Key feature": "Facilitates tumor invasion"
                },
                "Acne": {
                    "Structure involved": "Sebaceous glands and hair follicles",
                    "Mechanism": "Oversecretion of sebum clogs hair follicles",
                    "Key feature": "Characteristic inflamed lesions"
                },
                "Recurrent sebaceous cyst": {
                    "Structure involved": "Sebaceous (holocrine) gland",
                    "Mechanism": "Drainage leaves the epithelial lining behind",
                    "Key feature": "Recurs unless the entire cyst wall is excised"
                }
            }
        }
    ]
}
