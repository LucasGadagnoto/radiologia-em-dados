SELECT COUNT(*) AS exames, COUNT(DISTINCT paciente_id) AS pessoas FROM exames;

SELECT turno, COUNT(*) AS exames,
       SUM(CASE WHEN modalidade = 'TC' THEN 1 ELSE 0 END) AS tomografias,
       ROUND(100.0 * SUM(CASE WHEN modalidade = 'TC' THEN 1 ELSE 0 END) / COUNT(*), 1) AS percentual_tc,
       COUNT(espera_min) AS esperas_conhecidas
FROM exames
GROUP BY turno
ORDER BY turno;
