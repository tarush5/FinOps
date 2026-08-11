-- Seed data

INSERT INTO organizations (id, name) VALUES ('org-1', 'Acme Corp');

INSERT INTO users (id, org_id, email, password_hash, full_name, role) VALUES 
('user-1', 'org-1', 'admin@acme.com', 'hashed_pass', 'Admin User', 'admin'),
('user-2', 'org-1', 'analyst@acme.com', 'hashed_pass', 'Analyst User', 'user');

INSERT INTO clients (id, org_id, name, industry, contact_email) VALUES 
('client-1', 'org-1', 'Client A', 'Finance', 'a@client.com'),
('client-2', 'org-1', 'Client B', 'Retail', 'b@client.com'),
('client-3', 'org-1', 'Client C', 'Healthcare', 'c@client.com'),
('client-4', 'org-1', 'Client D', 'Tech', 'd@client.com');

INSERT INTO data_sources (id, client_id, name, source_type) VALUES
('ds-1', 'client-1', 'Internal DB', 'Database'),
('ds-2', 'client-1', 'Bank API', 'API');

INSERT INTO field_mappings (id, data_source_id, source_field, target_field) VALUES
('fm-1', 'ds-1', 'txn_id', 'reference_id'),
('fm-2', 'ds-1', 'txn_amount', 'amount');

-- Sample transactions
INSERT INTO transactions (id, client_id, reference_id, amount, currency, transaction_date, status)
SELECT 
    'txn-' || g.i,
    'client-1',
    'REF-' || g.i,
    (RANDOM() * 1000)::NUMERIC(15,2),
    'USD',
    CURRENT_DATE - (RANDOM() * 30)::INT,
    'Pending'
FROM generate_series(1, 500) AS g(i);

INSERT INTO industry_templates (id, industry_name, template_config) VALUES
('tmpl-1', 'Finance', '{"rules": ["strict_match"]}');
