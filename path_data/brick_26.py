BRICK = {
    "brick_num": 26,
    "brick_title": "Introduction to Neoplasia",
    "games": [
        {
            "slug": "tumor_nomenclature",
            "title": "Tumor Nomenclature by Tissue of Origin",
            "subtitle": "Match each tissue of origin to its prefix, benign name, and malignant name",
            "categories": ["Prefix", "Benign Tumor", "Malignant Tumor"],
            "data": {
                "Glandular epithelium": {
                    "Prefix": "adeno-",
                    "Benign Tumor": "Adenoma",
                    "Malignant Tumor": "Adenocarcinoma"
                },
                "Squamous epithelium": {
                    "Prefix": "squamous",
                    "Benign Tumor": "Squamous cell papilloma",
                    "Malignant Tumor": "Squamous cell carcinoma"
                },
                "Smooth muscle": {
                    "Prefix": "leiomyo-",
                    "Benign Tumor": "Leiomyoma",
                    "Malignant Tumor": "Leiomyosarcoma"
                },
                "Skeletal muscle": {
                    "Prefix": "rhabdomyo-",
                    "Benign Tumor": "Rhabdomyoma",
                    "Malignant Tumor": "Rhabdomyosarcoma"
                },
                "Bone": {
                    "Prefix": "osteo-",
                    "Benign Tumor": "Osteoma",
                    "Malignant Tumor": "Osteosarcoma"
                },
                "Fat": {
                    "Prefix": "lipo-",
                    "Benign Tumor": "Lipoma",
                    "Malignant Tumor": "Liposarcoma"
                }
            }
        },
        {
            "slug": "benign_vs_malignant",
            "title": "Benign vs Malignant Tumors",
            "subtitle": "Match each feature to how it appears in benign versus malignant tumors",
            "categories": ["Feature", "Benign Tumor", "Malignant Tumor"],
            "data": {
                "Metastatic potential": {
                    "Feature": "Ability to spread to distant sites",
                    "Benign Tumor": "Cannot metastasize",
                    "Malignant Tumor": "Can metastasize (defining feature)"
                },
                "Differentiation": {
                    "Feature": "Resemblance to cell of origin",
                    "Benign Tumor": "Usually well-differentiated",
                    "Malignant Tumor": "Well-differentiated to anaplastic"
                },
                "Mitotic activity": {
                    "Feature": "Rate of cell division seen",
                    "Benign Tumor": "Little mitotic activity",
                    "Malignant Tumor": "Often high mitotic activity"
                },
                "Necrosis": {
                    "Feature": "Areas of dead tumor tissue",
                    "Benign Tumor": "Typically absent",
                    "Malignant Tumor": "Often present"
                },
                "Capsule": {
                    "Feature": "Fibrous border around tumor",
                    "Benign Tumor": "Usually encapsulated",
                    "Malignant Tumor": "Usually lacks a capsule"
                },
                "Growth rate": {
                    "Feature": "Speed of tumor enlargement",
                    "Benign Tumor": "Tends to grow slowly",
                    "Malignant Tumor": "Often grows rapidly"
                }
            }
        },
        {
            "slug": "cellular_changes",
            "images": {"Metaplasia": "pic_img/fig-path-03-21.jpg", "Dysplasia": "pic_img/fig-path-34-17.jpg", "Anaplasia": "pic_img/fig-path-26-04.jpg", "Carcinoma in situ": "pic_img/fig-path-33-04.jpg"},
            "title": "Cellular Changes on the Path to Cancer",
            "subtitle": "Match each cellular change to its definition, nature, and classic example",
            "categories": ["Definition", "Nature", "Classic Example"],
            "data": {
                "Neoplasia": {
                    "Definition": "Unregulated monoclonal proliferation of cells",
                    "Nature": "Autonomous new growth (tumor)",
                    "Classic Example": "Uterine leiomyoma (fibroid)"
                },
                "Metaplasia": {
                    "Definition": "Replacement of one mature cell type by another",
                    "Nature": "Adaptive change, usually reversible",
                    "Classic Example": "Barrett esophagus (squamous to columnar)"
                },
                "Dysplasia": {
                    "Definition": "Disordered growth with atypical epithelial cells",
                    "Nature": "Pre-cancerous; often precedes cancer",
                    "Classic Example": "Cervical intraepithelial neoplasia (CIN)"
                },
                "Anaplasia": {
                    "Definition": "Tumor cells with no resemblance to origin",
                    "Nature": "Undifferentiated; hallmark of malignancy",
                    "Classic Example": "De-differentiated chondrosarcoma"
                },
                "Carcinoma in situ": {
                    "Definition": "Cancer cells that have not breached the basement membrane",
                    "Nature": "Pre-invasive stage 0; curable by excision",
                    "Classic Example": "High-grade cervical lesion (CIN III)"
                }
            }
        },
        {
            "slug": "deceptive_names",
            "title": "Names That Break the Rules",
            "subtitle": "Match each lesion whose name is misleading to its nature, origin, and key feature",
            "categories": ["Nature", "Cell/Tissue of Origin", "Key Feature"],
            "data": {
                "Papilloma": {
                    "Nature": "Benign",
                    "Cell/Tissue of Origin": "Epithelium",
                    "Key Feature": "Finger-like papillary projections"
                },
                "Nevus": {
                    "Nature": "Benign",
                    "Cell/Tissue of Origin": "Melanocytes",
                    "Key Feature": "Common mole; melanoma reserved for malignant form"
                },
                "Lymphoma": {
                    "Nature": "Malignant",
                    "Cell/Tissue of Origin": "Lymphocytes",
                    "Key Feature": "-oma suffix but malignant"
                },
                "Seminoma": {
                    "Nature": "Malignant",
                    "Cell/Tissue of Origin": "Male germ cells",
                    "Key Feature": "Sounds benign but malignant"
                },
                "Hamartoma": {
                    "Nature": "Non-neoplastic",
                    "Cell/Tissue of Origin": "Disorganized indigenous tissue",
                    "Key Feature": "Pulmonary hamartoma; seen in tuberous sclerosis"
                },
                "Choristoma": {
                    "Nature": "Non-neoplastic",
                    "Cell/Tissue of Origin": "Normal cells in an abnormal location",
                    "Key Feature": "e.g. thyroid tissue within the thymus"
                }
            }
        }
    ]
}
