--Nome dos agentes e funcao
SELECT display_name, role_name FROM agents

-- Quantidade de agentes por funcao
SELECT role_name, count(*) FOR agents GROUP BY role_name

-- agentes jogaveis e nao jogaveis
SELECT is_playable_character, count(*) FROM agents GROUP BY is_playable_character

-- 3. Lista de mapas disponíveis

SELECT display_name FROM maps

-- 4. Quantidade de armas por categoria
SELECT category, count(*) FROM weapons GROUP BY category

-- -- 5. Armas com custo no shop

SELECT display_name FROM weapons WHERE cost > 0