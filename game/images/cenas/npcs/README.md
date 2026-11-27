# Dynamic NPC scene gallery

The shared Actions menu discovers images in `game/images/cenas/npcs/<npc_id>/<category>/`. Only use this directory for curated scenes involving adults who freely consent. No files from the prison, slave market, or subsoil are imported automatically.

Example: `silas/gallery/01.webp`, `mira/private/01.png`. Use zero-padded numbers to control order. PNG, WEBP, JPG, JPEG, JFIF are supported. Directly placing images inside the NPC ID directory creates a Gallery category. Other folder names become category labels. Private/privado requires 4 hearts; other categories require 3. Hearts gate access, not consent.

Existing eligible IDs: silas, kaela, mira, freya, lyra, laura, sasha, thokash, rona, nocturna, scarlett, sword_maiden, valeria. Future eligible Highbridge NPCs can opt in with `"acoes_npc_md": True` in their NPC metadata. Keep IDs lowercase.

Existing artwork is not copied or relocated by this change. Only the shared menu is added. Review the character's age and consent context before adding files.
