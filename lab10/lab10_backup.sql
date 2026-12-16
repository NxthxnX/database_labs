--
-- PostgreSQL database dump
--

\restrict Sdxm1Uewgyjzvz3D3Pd3cBaQUvJsez3TMDm7Slfkg4uku7wWvSGAtK449gjUJlL

-- Dumped from database version 16.16 (Ubuntu 16.16-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.16 (Ubuntu 16.16-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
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
-- Name: laptop; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.laptop (
    id integer NOT NULL,
    product_id character varying(50),
    speed smallint,
    ram smallint,
    hd real,
    price numeric(10,2),
    screen smallint
);


--
-- Name: pc; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.pc (
    id integer NOT NULL,
    product_id character varying(50),
    speed smallint,
    ram smallint,
    hd real,
    cd character varying(10),
    price numeric(10,2)
);


--
-- Name: printer; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.printer (
    id integer NOT NULL,
    product_id character varying(50),
    color character(1),
    type character varying(10),
    price numeric(10,2)
);


--
-- Name: product; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.product (
    id character varying(50) NOT NULL,
    maker character varying(50),
    type character varying(50)
);


--
-- Data for Name: laptop; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.laptop (id, product_id, speed, ram, hd, price, screen) FROM stdin;
1	1298	350	32	4	700.00	11
2	1321	500	64	8	970.00	12
3	1750	750	128	12	1200.00	14
4	1298	600	64	10	1050.00	15
5	1752	750	128	10	1150.00	14
6	1298	450	64	10	950.00	12
7	1299	650	64	12	850.00	13
8	1297	850	128	10	750.00	14
\.


--
-- Data for Name: pc; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.pc (id, product_id, speed, ram, hd, cd, price) FROM stdin;
1	1232	500	64	5	12x	600.00
10	1260	500	32	10	12x	350.00
11	1233	900	128	40	40x	980.00
12	1233	800	128	20	50x	970.00
2	1121	750	128	14	40x	850.00
3	1233	500	64	5	12x	600.00
4	1121	600	128	14	40x	850.00
5	1121	600	128	8	40x	850.00
6	1233	750	128	20	50x	950.00
7	1232	500	32	10	12x	400.00
8	1232	450	64	8	24x	350.00
9	1232	450	32	10	24x	350.00
\.


--
-- Data for Name: printer; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.printer (id, product_id, color, type, price) FROM stdin;
1	1276	n	Laser	400.00
2	1433	y	Jet	270.00
3	1434	y	Jet	290.00
4	1401	n	Matrix	150.00
5	1408	n	Matrix	270.00
6	1288	n	Laser	400.00
\.


--
-- Data for Name: product; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.product (id, maker, type) FROM stdin;
1232	A	PC
1233	A	PC
1276	A	Printer
1298	A	Laptop
1401	A	Printer
1408	A	Printer
1752	A	Laptop
1121	B	PC
1750	B	Laptop
1321	C	Laptop
1288	D	Printer
1433	D	Printer
1260	E	PC
1434	E	Printer
2112	E	PC
2113	E	PC
\.


--
-- Name: laptop laptop_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.laptop
    ADD CONSTRAINT laptop_pkey PRIMARY KEY (id);


--
-- Name: pc pc_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.pc
    ADD CONSTRAINT pc_pkey PRIMARY KEY (id);


--
-- Name: printer printer_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.printer
    ADD CONSTRAINT printer_pkey PRIMARY KEY (id);


--
-- Name: product product_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.product
    ADD CONSTRAINT product_pkey PRIMARY KEY (id);


--
-- PostgreSQL database dump complete
--

\unrestrict Sdxm1Uewgyjzvz3D3Pd3cBaQUvJsez3TMDm7Slfkg4uku7wWvSGAtK449gjUJlL

