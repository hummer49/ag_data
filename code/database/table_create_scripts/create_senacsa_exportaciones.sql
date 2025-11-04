/*
    author: hummer_49
    date: november 2025


*/

DROP TABLE IF EXISTS senacsa_exportaciones CASCADE;

CREATE TABLE senacsa_exportaciones (
    -- Columns
    concepto VARCHAR(50) NOT NULL,
    periodo DATE NOT NULL,
    peso_neto_kg_acum NUMERIC(15,2),
    valor_fob_usd_acum NUMERIC(15,2),
    created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW() NOT NULL,
    created_by VARCHAR(50) NOT NULL,
    -- PK
    PRIMARY KEY(concepto, periodo)
)

COMMENT ON TABLE senacsa_exportaciones IS 'Data related to SENACSA (Servicio Nacional de Calidad y Salud Animal) exportations.';