--
-- PostgreSQL database dump
--


-- Dumped from database version 17.12
-- Dumped by pg_dump version 17.12

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: alembic_version; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.alembic_version (
    version_num character varying(32) NOT NULL
);


--
-- Name: events; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.events (
    id uuid NOT NULL,
    created_at timestamp with time zone NOT NULL,
    updated_at timestamp with time zone NOT NULL,
    user_id uuid NOT NULL,
    title character varying(150) NOT NULL,
    type character varying(16) NOT NULL,
    date date NOT NULL,
    value numeric(14,2),
    notes character varying(1000),
    CONSTRAINT ck_event_title CHECK ((length(TRIM(BOTH FROM title)) > 0)),
    CONSTRAINT ck_event_type CHECK (((type)::text = ANY ((ARRAY['salario'::character varying, 'extra'::character varying, 'fixo'::character varying, 'recorrente'::character varying, 'vencimento'::character varying, 'outro'::character varying])::text[]))),
    CONSTRAINT ck_event_value CHECK (((value IS NULL) OR ((value >= (0)::numeric) AND (value <= 999999999999.99))))
);


--
-- Name: goals; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.goals (
    id uuid NOT NULL,
    created_at timestamp with time zone NOT NULL,
    updated_at timestamp with time zone NOT NULL,
    user_id uuid NOT NULL,
    name character varying(100) NOT NULL,
    target numeric(14,2) NOT NULL,
    current numeric(14,2) NOT NULL,
    emoji character varying(32),
    CONSTRAINT ck_goal_current CHECK (((current >= (0)::numeric) AND (current <= 999999999999.99))),
    CONSTRAINT ck_goal_name CHECK ((length(TRIM(BOTH FROM name)) > 0)),
    CONSTRAINT ck_goal_target CHECK (((target > (0)::numeric) AND (target <= 999999999999.99)))
);


--
-- Name: import_batches; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.import_batches (
    id uuid NOT NULL,
    created_at timestamp with time zone NOT NULL,
    updated_at timestamp with time zone NOT NULL,
    user_id uuid NOT NULL,
    source character varying(200) NOT NULL,
    digest character varying(64) NOT NULL
);


--
-- Name: login_buckets; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.login_buckets (
    key character varying(64) NOT NULL,
    window_start integer NOT NULL,
    count integer NOT NULL
);


--
-- Name: transactions; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.transactions (
    id uuid NOT NULL,
    created_at timestamp with time zone NOT NULL,
    updated_at timestamp with time zone NOT NULL,
    user_id uuid NOT NULL,
    description character varying(200) NOT NULL,
    value numeric(14,2) NOT NULL,
    type character varying(7) NOT NULL,
    method character varying(20) NOT NULL,
    category character varying(32) NOT NULL,
    date date NOT NULL,
    CONSTRAINT ck_transaction_category CHECK (((category)::text = ANY ((ARRAY['geral'::character varying, 'alimentação'::character varying, 'moradia'::character varying, 'transporte'::character varying, 'saúde'::character varying, 'educação'::character varying, 'lazer'::character varying, 'assinaturas'::character varying, 'vestuário'::character varying, 'salário'::character varying, 'freelance'::character varying, 'investimentos'::character varying, 'outros'::character varying])::text[]))),
    CONSTRAINT ck_transaction_description CHECK ((length(TRIM(BOTH FROM description)) > 0)),
    CONSTRAINT ck_transaction_method CHECK (((method)::text = ANY ((ARRAY['pix'::character varying, 'cartao'::character varying, 'debito'::character varying, 'dinheiro'::character varying, 'boleto'::character varying, 'ted'::character varying])::text[]))),
    CONSTRAINT ck_transaction_type CHECK (((type)::text = ANY ((ARRAY['receita'::character varying, 'despesa'::character varying])::text[]))),
    CONSTRAINT ck_transaction_value CHECK (((value > (0)::numeric) AND (value <= 999999999999.99)))
);


--
-- Name: users; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.users (
    id uuid NOT NULL,
    created_at timestamp with time zone NOT NULL,
    updated_at timestamp with time zone NOT NULL,
    name character varying(100) NOT NULL,
    email character varying(254) NOT NULL,
    password_hash character varying(255) NOT NULL,
    active boolean NOT NULL,
    token_version integer NOT NULL
);


--
-- Name: alembic_version alembic_version_pkc; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.alembic_version
    ADD CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num);


--
-- Name: events events_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.events
    ADD CONSTRAINT events_pkey PRIMARY KEY (id);


--
-- Name: goals goals_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.goals
    ADD CONSTRAINT goals_pkey PRIMARY KEY (id);


--
-- Name: import_batches import_batches_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.import_batches
    ADD CONSTRAINT import_batches_pkey PRIMARY KEY (id);


--
-- Name: login_buckets login_buckets_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.login_buckets
    ADD CONSTRAINT login_buckets_pkey PRIMARY KEY (key);


--
-- Name: transactions transactions_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.transactions
    ADD CONSTRAINT transactions_pkey PRIMARY KEY (id);


--
-- Name: users users_email_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_email_key UNIQUE (email);


--
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- Name: ix_events_owner_date; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_events_owner_date ON public.events USING btree (user_id, date, id);


--
-- Name: ix_goals_owner_created; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_goals_owner_created ON public.goals USING btree (user_id, created_at, id);


--
-- Name: ix_transactions_owner_date; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_transactions_owner_date ON public.transactions USING btree (user_id, date, id);


--
-- Name: uq_import_owner_digest; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX uq_import_owner_digest ON public.import_batches USING btree (user_id, digest);


--
-- Name: events events_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.events


--
-- Name: goals goals_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.goals


--
-- Name: import_batches import_batches_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.import_batches


--
-- Name: transactions transactions_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.transactions


--
-- PostgreSQL database dump complete
--


