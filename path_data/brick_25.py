BRICK = {
    "brick_num": 25,
    "brick_title": "Infectious/Inflammatory Causes of Jaundice",
    "games": [
        {
            "slug": "liver_disease_overview",
            "images": {"Primary Sclerosing Cholangitis": "pic_img/papic-039.jpg", "Autoimmune Hepatitis": "pic_img/fig-path-25-01.jpg", "Primary Biliary Cholangitis": "pic_img/fig-path-25-03.jpg"},
            "title": "Inflammatory Liver Diseases at a Glance",
            "subtitle": "Match each cause of jaundice to the structure it attacks, its typical patient, and a key association",
            "categories": ["Structure Attacked", "Typical Patient", "Genetic / Disease Association"],
            "data": {
                "Autoimmune Hepatitis": {
                    "Structure Attacked": "Hepatocytes at the interface and hepatic parenchyma",
                    "Typical Patient": "Woman (78% female), often with another autoimmune disease",
                    "Genetic / Disease Association": "HLA-DR3/DR4; type 1 diabetes, thyroiditis, celiac sprue"
                },
                "Primary Biliary Cholangitis": {
                    "Structure Attacked": "Small and medium intrahepatic bile ducts",
                    "Typical Patient": "Woman aged 40-50 (9:1 female predominance)",
                    "Genetic / Disease Association": "Sjogren syndrome, systemic sclerosis, thyroiditis"
                },
                "Primary Sclerosing Cholangitis": {
                    "Structure Attacked": "Extrahepatic and large intrahepatic bile ducts",
                    "Typical Patient": "Man in the 3rd to 5th decade of life",
                    "Genetic / Disease Association": "HLA-B8; ulcerative colitis / inflammatory bowel disease"
                },
                "Chronic Hepatitis C": {
                    "Structure Attacked": "Hepatocytes with portal lymphocytic inflammation",
                    "Typical Patient": "IV drug user with chronic infection over 6 months",
                    "Genetic / Disease Association": "Parenteral (needle-stick, IV drug) or sexual transmission"
                }
            }
        },
        {
            "slug": "histo_buzzwords",
            "images": {"Primary Sclerosing Cholangitis": "pic_img/papic-099.jpg", "Autoimmune Hepatitis": "pic_img/fig-path-25-01.jpg", "Primary Biliary Cholangitis": "pic_img/fig-path-25-03.jpg"},
            "title": "Histology and Diagnostic Buzzwords",
            "subtitle": "Match each liver disease to its hallmark histology, its signature buzzword, and the confirmatory test",
            "categories": ["Hallmark Histology", "Signature Buzzword", "Confirmatory Test"],
            "data": {
                "Autoimmune Hepatitis": {
                    "Hallmark Histology": "Interface inflammation with focal hepatocyte necrosis",
                    "Signature Buzzword": "Numerous plasma cells in clusters",
                    "Confirmatory Test": "Autoantibodies plus elevated serum IgG plus biopsy"
                },
                "Primary Biliary Cholangitis": {
                    "Hallmark Histology": "Lymphocytic/granulomatous bile duct destruction",
                    "Signature Buzzword": "Florid duct lesion",
                    "Confirmatory Test": "Elevated alkaline phosphatase plus anti-mitochondrial antibody"
                },
                "Primary Sclerosing Cholangitis": {
                    "Hallmark Histology": "Periductal fibrosis obliterating small bile ducts",
                    "Signature Buzzword": "Onion-skin concentric scar; beading on cholangiography",
                    "Confirmatory Test": "ERCP / MRCP of the biliary tract"
                },
                "Chronic Hepatitis C": {
                    "Hallmark Histology": "Portal lymphoplasmacytic inflammation with fibrosis",
                    "Signature Buzzword": "Bridging fibrosis (blue) on trichrome stain",
                    "Confirmatory Test": "HCV RNA PCR plus anti-HCV antibodies"
                }
            }
        },
        {
            "slug": "clinical_course",
            "images": {"Primary Sclerosing Cholangitis": "pic_img/papic-039.jpg", "Autoimmune Hepatitis": "pic_img/fig-path-25-01.jpg", "Primary Biliary Cholangitis": "pic_img/fig-path-25-03.jpg"},
            "title": "Presentation and Progression",
            "subtitle": "Match each disease to its presenting symptoms, a distinguishing lab, and its complication",
            "categories": ["Presenting Symptoms", "Distinguishing Lab", "Complication / Outcome"],
            "data": {
                "Autoimmune Hepatitis": {
                    "Presenting Symptoms": "Asymptomatic, acute liver failure, or fatigue and anorexia",
                    "Distinguishing Lab": "Markedly elevated AST/ALT with high serum IgG",
                    "Complication / Outcome": "Cirrhosis; accounts for 3-5% of all liver transplants"
                },
                "Primary Biliary Cholangitis": {
                    "Presenting Symptoms": "Fatigue, pruritus, right upper quadrant pain; late jaundice",
                    "Distinguishing Lab": "Elevated serum alkaline phosphatase, often asymptomatic",
                    "Complication / Outcome": "Cirrhosis with splenomegaly and portal hypertension"
                },
                "Primary Sclerosing Cholangitis": {
                    "Presenting Symptoms": "Fatigue, pruritus, jaundice; nearly half are asymptomatic",
                    "Distinguishing Lab": "Elevated alkaline phosphatase with beaded ducts on imaging",
                    "Complication / Outcome": "Cirrhosis in 15-25%; often requires liver transplant"
                },
                "Chronic Hepatitis C": {
                    "Presenting Symptoms": "Fatigue, malaise, loss of appetite, occasional jaundice",
                    "Distinguishing Lab": "Persistently elevated transaminases beyond 6 months",
                    "Complication / Outcome": "Progression to cirrhosis and liver failure needing transplant"
                }
            }
        },
        {
            "slug": "autoantibodies",
            "title": "Autoantibodies and Serologies",
            "subtitle": "Match each antibody to its associated disease, its frequency, and an interpretive note",
            "categories": ["Associated Disease", "Frequency / Population", "Interpretive Note"],
            "data": {
                "Anti-mitochondrial antibody (AMA)": {
                    "Associated Disease": "Primary biliary cholangitis",
                    "Frequency / Population": "Elevated in 95% of patients with PBC",
                    "Interpretive Note": "Also seen in lupus and autoimmune hepatitis"
                },
                "Anti-smooth muscle actin (SMA)": {
                    "Associated Disease": "Type I autoimmune hepatitis",
                    "Frequency / Population": "Present in most classic (type I) AIH cases",
                    "Interpretive Note": "More specific for AIH than ANA"
                },
                "Anti-LKM-1": {
                    "Associated Disease": "Type II autoimmune hepatitis",
                    "Frequency / Population": "More common in children",
                    "Interpretive Note": "Directed against liver-kidney microsome-1"
                },
                "p-ANCA": {
                    "Associated Disease": "Primary sclerosing cholangitis",
                    "Frequency / Population": "Elevated in 30-80% of PSC cases",
                    "Interpretive Note": "Also seen in vasculitis and inflammatory bowel disease"
                },
                "Anti-HCV antibody": {
                    "Associated Disease": "Viral hepatitis C",
                    "Frequency / Population": "Positive after HCV exposure",
                    "Interpretive Note": "Positive IgG with negative PCR indicates past infection"
                },
                "Antinuclear antibody (ANA)": {
                    "Associated Disease": "Nonspecific (AIH and PBC)",
                    "Frequency / Population": "Elevated in about 50% of PBC cases",
                    "Interpretive Note": "Not specific; seen across many autoimmune conditions"
                }
            }
        }
    ]
}
