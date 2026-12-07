BRICK = {
    "brick_num": 8,
    "brick_title": "Wound Healing and Tissue Repair",
    "games": [
        {
            "slug": "tissue_healing_capacity",
            "title": "Tissue Types & Healing Capacity",
            "subtitle": "Match each tissue class to its cell-cycle behavior, healing capacity, and a representative example",
            "categories": ["Cell-Cycle Behavior", "Healing Capacity", "Representative Example"],
            "data": {
                "Labile tissue": {
                    "Cell-Cycle Behavior": "Continuously dividing cells",
                    "Healing Capacity": "Regenerates readily as long as the ECM is intact",
                    "Representative Example": "Colonic/GI columnar epithelium, skin, bone marrow"
                },
                "Stable tissue": {
                    "Cell-Cycle Behavior": "Quiescent (G0); must be primed to divide",
                    "Healing Capacity": "Can regenerate after injury once stimulated",
                    "Representative Example": "Hepatocytes of the liver"
                },
                "Permanent tissue": {
                    "Cell-Cycle Behavior": "Nondividing cells",
                    "Healing Capacity": "Heals only by replacement/scarring, not regeneration",
                    "Representative Example": "Neurons, cardiac muscle, skeletal muscle"
                },
                "Granulation tissue": {
                    "Cell-Cycle Behavior": "Actively proliferating fibroblasts and vessels",
                    "Healing Capacity": "Weak, temporary repair tissue later replaced by collagen",
                    "Representative Example": "Pink, granular tissue seen beneath a healing scab"
                }
            }
        },
        {
            "slug": "growth_factors_repair",
            "title": "Growth Factors in Tissue Repair",
            "subtitle": "Match each growth factor to its principal source, target cell, and key function",
            "categories": ["Principal Source", "Target Cell", "Key Function"],
            "data": {
                "EGF": {
                    "Principal Source": "Activated macrophages and epithelial cells",
                    "Target Cell": "Epithelial cells",
                    "Key Function": "Stimulates epithelial proliferation and migration; promotes granulation tissue"
                },
                "VEGF": {
                    "Principal Source": "Mesenchymal cells",
                    "Target Cell": "Endothelial cells",
                    "Key Function": "Stimulates endothelial proliferation (angiogenesis); increases vascular permeability"
                },
                "PDGF": {
                    "Principal Source": "Platelets and macrophages",
                    "Target Cell": "Smooth muscle cells and fibroblasts",
                    "Key Function": "Chemotactic recruitment; recruits smooth muscle to stabilize new vessels"
                },
                "TGF-beta": {
                    "Principal Source": "Platelets, T lymphocytes, and macrophages",
                    "Target Cell": "Fibroblasts",
                    "Key Function": "Stimulates collagen/ECM synthesis; suppresses inflammation"
                },
                "HGF": {
                    "Principal Source": "Nonparenchymal (mesenchymal) liver cells",
                    "Target Cell": "Hepatocytes",
                    "Key Function": "Primes hepatocytes to move from G0 into the proliferating G1 stage"
                }
            }
        },
        {
            "slug": "first_intention_timeline",
            "title": "Timeline of Healing by First Intention",
            "subtitle": "Match each time point to the predominant cell/tissue and the key event of primary wound healing",
            "categories": ["Predominant Cell / Tissue", "Key Event"],
            "data": {
                "Within 24 hours": {
                    "Predominant Cell / Tissue": "Neutrophils",
                    "Key Event": "Blood clot forms; neutrophils (first responders) migrate toward the incision"
                },
                "24 to 48 hours": {
                    "Predominant Cell / Tissue": "Epithelial cells (keratinocytes)",
                    "Key Event": "Epithelial cells migrate and proliferate along the dermis to cover the wound"
                },
                "Day 3": {
                    "Predominant Cell / Tissue": "Macrophages",
                    "Key Event": "Replace neutrophils; clear debris and fibrin; signal angiogenesis and ECM deposition"
                },
                "Day 5": {
                    "Predominant Cell / Tissue": "Granulation tissue (fibroblasts + new vessels)",
                    "Key Event": "Fills the reparative space; neovascularization peaks; collagen synthesis begins"
                },
                "Week 2 to Month 1": {
                    "Predominant Cell / Tissue": "Collagen / maturing fibrotic scar",
                    "Key Event": "Collagen accumulates; inflammation and vascularity fade; epidermis returns to normal"
                }
            }
        },
        {
            "slug": "repair_complications",
            "images": {"Hypertrophic scar": "pic_img/fig-path-08-04.jpg", "Keloid": "pic_img/fig-path-08-04-b.jpg"},
            "title": "Complications of Wound Repair",
            "subtitle": "Match each repair abnormality to its underlying mechanism and classic clinical setting",
            "categories": ["Underlying Mechanism", "Classic Clinical Setting"],
            "data": {
                "Dehiscence": {
                    "Underlying Mechanism": "Inadequate wound strength; reopening of a closed incision",
                    "Classic Clinical Setting": "Postsurgical wound in the early postoperative period"
                },
                "Hypertrophic scar": {
                    "Underlying Mechanism": "Excess collagen deposition confined within the original wound borders",
                    "Classic Clinical Setting": "Healing wound; the raised scar often regresses over time"
                },
                "Keloid": {
                    "Underlying Mechanism": "Exuberant, haphazard eosinophilic collagen extending beyond wound margins",
                    "Classic Clinical Setting": "Ear piercings/skin injury; does not regress and may need excision"
                },
                "Contracture": {
                    "Underlying Mechanism": "Myofibroblast-mediated contraction tightening the healed tissue",
                    "Classic Clinical Setting": "Severe burns over joints, limiting joint mobility"
                }
            }
        }
    ]
}
