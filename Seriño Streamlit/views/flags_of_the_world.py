
"""Flags of the World: an offline country and flag reference."""

import streamlit as st

from core.ui import setup_page


setup_page(
    "flags",
    "Flags of the World",
    "Explore the flags and countries of the world.",
    "🌍",
)


# ---------------------------------------------------------
# COUNTRY DATABASE
# UN member states plus the Holy See and Palestine.
# Format: country name, ISO alpha-2 code, continent.
# ---------------------------------------------------------

COUNTRIES = [
    ("Afghanistan", "AF", "Asia"),
    ("Albania", "AL", "Europe"),
    ("Algeria", "DZ", "Africa"),
    ("Andorra", "AD", "Europe"),
    ("Angola", "AO", "Africa"),
    ("Antigua and Barbuda", "AG", "North America"),
    ("Argentina", "AR", "South America"),
    ("Armenia", "AM", "Asia"),
    ("Australia", "AU", "Oceania"),
    ("Austria", "AT", "Europe"),
    ("Azerbaijan", "AZ", "Asia"),
    ("Bahamas", "BS", "North America"),
    ("Bahrain", "BH", "Asia"),
    ("Bangladesh", "BD", "Asia"),
    ("Barbados", "BB", "North America"),
    ("Belarus", "BY", "Europe"),
    ("Belgium", "BE", "Europe"),
    ("Belize", "BZ", "North America"),
    ("Benin", "BJ", "Africa"),
    ("Bhutan", "BT", "Asia"),
    ("Bolivia", "BO", "South America"),
    ("Bosnia and Herzegovina", "BA", "Europe"),
    ("Botswana", "BW", "Africa"),
    ("Brazil", "BR", "South America"),
    ("Brunei", "BN", "Asia"),
    ("Bulgaria", "BG", "Europe"),
    ("Burkina Faso", "BF", "Africa"),
    ("Burundi", "BI", "Africa"),
    ("Cabo Verde", "CV", "Africa"),
    ("Cambodia", "KH", "Asia"),
    ("Cameroon", "CM", "Africa"),
    ("Canada", "CA", "North America"),
    ("Central African Republic", "CF", "Africa"),
    ("Chad", "TD", "Africa"),
    ("Chile", "CL", "South America"),
    ("China", "CN", "Asia"),
    ("Colombia", "CO", "South America"),
    ("Comoros", "KM", "Africa"),
    ("Congo", "CG", "Africa"),
    ("Costa Rica", "CR", "North America"),
    ("Côte d'Ivoire", "CI", "Africa"),
    ("Croatia", "HR", "Europe"),
    ("Cuba", "CU", "North America"),
    ("Cyprus", "CY", "Europe"),
    ("Czechia", "CZ", "Europe"),
    ("Democratic Republic of the Congo", "CD", "Africa"),
    ("Denmark", "DK", "Europe"),
    ("Djibouti", "DJ", "Africa"),
    ("Dominica", "DM", "North America"),
    ("Dominican Republic", "DO", "North America"),
    ("Ecuador", "EC", "South America"),
    ("Egypt", "EG", "Africa"),
    ("El Salvador", "SV", "North America"),
    ("Equatorial Guinea", "GQ", "Africa"),
    ("Eritrea", "ER", "Africa"),
    ("Estonia", "EE", "Europe"),
    ("Eswatini", "SZ", "Africa"),
    ("Ethiopia", "ET", "Africa"),
    ("Fiji", "FJ", "Oceania"),
    ("Finland", "FI", "Europe"),
    ("France", "FR", "Europe"),
    ("Gabon", "GA", "Africa"),
    ("Gambia", "GM", "Africa"),
    ("Georgia", "GE", "Asia"),
    ("Germany", "DE", "Europe"),
    ("Ghana", "GH", "Africa"),
    ("Greece", "GR", "Europe"),
    ("Grenada", "GD", "North America"),
    ("Guatemala", "GT", "North America"),
    ("Guinea", "GN", "Africa"),
    ("Guinea-Bissau", "GW", "Africa"),
    ("Guyana", "GY", "South America"),
    ("Haiti", "HT", "North America"),
    ("Honduras", "HN", "North America"),
    ("Hungary", "HU", "Europe"),
    ("Iceland", "IS", "Europe"),
    ("India", "IN", "Asia"),
    ("Indonesia", "ID", "Asia"),
    ("Iran", "IR", "Asia"),
    ("Iraq", "IQ", "Asia"),
    ("Ireland", "IE", "Europe"),
    ("Israel", "IL", "Asia"),
    ("Italy", "IT", "Europe"),
    ("Jamaica", "JM", "North America"),
    ("Japan", "JP", "Asia"),
    ("Jordan", "JO", "Asia"),
    ("Kazakhstan", "KZ", "Asia"),
    ("Kenya", "KE", "Africa"),
    ("Kiribati", "KI", "Oceania"),
    ("Kuwait", "KW", "Asia"),
    ("Kyrgyzstan", "KG", "Asia"),
    ("Laos", "LA", "Asia"),
    ("Latvia", "LV", "Europe"),
    ("Lebanon", "LB", "Asia"),
    ("Lesotho", "LS", "Africa"),
    ("Liberia", "LR", "Africa"),
    ("Libya", "LY", "Africa"),
    ("Liechtenstein", "LI", "Europe"),
    ("Lithuania", "LT", "Europe"),
    ("Luxembourg", "LU", "Europe"),
    ("Madagascar", "MG", "Africa"),
    ("Malawi", "MW", "Africa"),
    ("Malaysia", "MY", "Asia"),
    ("Maldives", "MV", "Asia"),
    ("Mali", "ML", "Africa"),
    ("Malta", "MT", "Europe"),
    ("Marshall Islands", "MH", "Oceania"),
    ("Mauritania", "MR", "Africa"),
    ("Mauritius", "MU", "Africa"),
    ("Mexico", "MX", "North America"),
    ("Micronesia", "FM", "Oceania"),
    ("Moldova", "MD", "Europe"),
    ("Monaco", "MC", "Europe"),
    ("Mongolia", "MN", "Asia"),
    ("Montenegro", "ME", "Europe"),
    ("Morocco", "MA", "Africa"),
    ("Mozambique", "MZ", "Africa"),
    ("Myanmar", "MM", "Asia"),
    ("Namibia", "NA", "Africa"),
    ("Nauru", "NR", "Oceania"),
    ("Nepal", "NP", "Asia"),
    ("Netherlands", "NL", "Europe"),
    ("New Zealand", "NZ", "Oceania"),
    ("Nicaragua", "NI", "North America"),
    ("Niger", "NE", "Africa"),
    ("Nigeria", "NG", "Africa"),
    ("North Korea", "KP", "Asia"),
    ("North Macedonia", "MK", "Europe"),
    ("Norway", "NO", "Europe"),
    ("Oman", "OM", "Asia"),
    ("Pakistan", "PK", "Asia"),
    ("Palau", "PW", "Oceania"),
    ("Palestine", "PS", "Asia"),
    ("Panama", "PA", "North America"),
    ("Papua New Guinea", "PG", "Oceania"),
    ("Paraguay", "PY", "South America"),
    ("Peru", "PE", "South America"),
    ("Philippines", "PH", "Asia"),
    ("Poland", "PL", "Europe"),
    ("Portugal", "PT", "Europe"),
    ("Qatar", "QA", "Asia"),
    ("Romania", "RO", "Europe"),
    ("Russia", "RU", "Europe"),
    ("Rwanda", "RW", "Africa"),
    ("Saint Kitts and Nevis", "KN", "North America"),
    ("Saint Lucia", "LC", "North America"),
    ("Saint Vincent and the Grenadines", "VC", "North America"),
    ("Samoa", "WS", "Oceania"),
    ("San Marino", "SM", "Europe"),
    ("Sao Tome and Principe", "ST", "Africa"),
    ("Saudi Arabia", "SA", "Asia"),
    ("Senegal", "SN", "Africa"),
    ("Serbia", "RS", "Europe"),
    ("Seychelles", "SC", "Africa"),
    ("Sierra Leone", "SL", "Africa"),
    ("Singapore", "SG", "Asia"),
    ("Slovakia", "SK", "Europe"),
    ("Slovenia", "SI", "Europe"),
    ("Solomon Islands", "SB", "Oceania"),
    ("Somalia", "SO", "Africa"),
    ("South Africa", "ZA", "Africa"),
    ("South Korea", "KR", "Asia"),
    ("South Sudan", "SS", "Africa"),
    ("Spain", "ES", "Europe"),
    ("Sri Lanka", "LK", "Asia"),
    ("Sudan", "SD", "Africa"),
    ("Suriname", "SR", "South America"),
    ("Sweden", "SE", "Europe"),
    ("Switzerland", "CH", "Europe"),
    ("Syria", "SY", "Asia"),
    ("Tajikistan", "TJ", "Asia"),
    ("Tanzania", "TZ", "Africa"),
    ("Thailand", "TH", "Asia"),
    ("Timor-Leste", "TL", "Asia"),
    ("Togo", "TG", "Africa"),
    ("Tonga", "TO", "Oceania"),
    ("Trinidad and Tobago", "TT", "North America"),
    ("Tunisia", "TN", "Africa"),
    ("Türkiye", "TR", "Asia"),
    ("Turkmenistan", "TM", "Asia"),
    ("Tuvalu", "TV", "Oceania"),
    ("Uganda", "UG", "Africa"),
    ("Ukraine", "UA", "Europe"),
    ("United Arab Emirates", "AE", "Asia"),
    ("United Kingdom", "GB", "Europe"),
    ("United States", "US", "North America"),
    ("Uruguay", "UY", "South America"),
    ("Uzbekistan", "UZ", "Asia"),
    ("Vanuatu", "VU", "Oceania"),
    ("Vatican City", "VA", "Europe"),
    ("Venezuela", "VE", "South America"),
    ("Vietnam", "VN", "Asia"),
    ("Yemen", "YE", "Asia"),
    ("Zambia", "ZM", "Africa"),
    ("Zimbabwe", "ZW", "Africa"),
]


# ---------------------------------------------------------
# FLAG GENERATOR
# ---------------------------------------------------------

def get_flag(country_code):
    """Convert an ISO alpha-2 code into its regional-indicator flag."""
    return "".join(
        chr(ord(character) + 127397)
        for character in country_code.upper()
    )


# ---------------------------------------------------------
# PAGE HEADER
# ---------------------------------------------------------

st.markdown(
    """
    <div style="
        padding: 25px;
        border-radius: 18px;
        background: linear-gradient(120deg, #142d3d, #205568);
        color: white;
        margin-bottom: 20px;
    ">
        <div style="font-size: 13px; letter-spacing: 3px; opacity: .8;">
            THE ENGINEER'S HUB • REFERENCE & KNOWLEDGE
        </div>
        <h1 style="color: white; margin: 8px 0;">🌍 Flags of the World</h1>
        <p style="color: #d6e8ed; margin: 0;">
            Discover countries, their flags, and their geographic regions.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# SEARCH AND FILTERS
# ---------------------------------------------------------

st.markdown("### Explore Countries")

search_col, region_col = st.columns([2, 1])

with search_col:
    search = st.text_input(
        "Search for a country",
        placeholder="Example: Philippines, Japan, Canada...",
    )

with region_col:
    region = st.selectbox(
        "Filter by continent",
        [
            "All regions",
            "Africa",
            "Asia",
            "Europe",
            "North America",
            "South America",
            "Oceania",
        ],
    )


filtered = [
    country
    for country in COUNTRIES
    if (not search or search.casefold() in country[0].casefold())
    and (region == "All regions" or country[2] == region)
]

st.caption(f"Showing {len(filtered)} of {len(COUNTRIES)} countries.")


# ---------------------------------------------------------
# COUNTRY SELECTOR
# ---------------------------------------------------------

if filtered:
    country_names = [country[0] for country in filtered]

    selected_name = st.selectbox(
        "Select a country to view its flag",
        country_names,
        key="flags_country_selector",
    )

    selected = next(
        country for country in filtered if country[0] == selected_name
    )

    name, code, continent = selected
    flag = get_flag(code)

    st.divider()

    flag_col, details_col = st.columns([1, 2])

    with flag_col:
        st.markdown(
            f"""
            <div style="
                border: 1px solid rgba(128,128,128,.25);
                border-radius: 18px;
                padding: 28px 12px;
                text-align: center;
            ">
                <div style="font-size: 100px; line-height: 1.4;">
                    {flag}
                </div>
                <div style="font-size: 13px; opacity: .65;">
                    NATIONAL FLAG
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with details_col:
        st.markdown(f"## {name}")
        st.markdown(f"**Flag:** {flag}")
        st.markdown(f"**Continent:** {continent}")
        st.markdown(f"**ISO country code:** `{code}`")

        st.caption(
            "The flag is generated from the country's ISO alpha-2 code "
            "using Unicode regional indicator symbols."
        )

    st.divider()

    st.markdown("### Country Directory")

    directory = [
        {
            "Flag": get_flag(country[1]),
            "Country": country[0],
            "Continent": country[2],
            "ISO Code": country[1],
        }
        for country in filtered
    ]

    st.dataframe(
        directory,
        use_container_width=True,
        hide_index=True,
        height=480,
    )

else:
    st.warning("No countries match your search or selected region.")


# ---------------------------------------------------------
# INFORMATION
# ---------------------------------------------------------

with st.expander("About this reference"):
    st.markdown(
        """
        - The directory contains **193 United Nations member states**,
          plus the **Holy See** and **Palestine**.
        - Country flags are represented using Unicode flag symbols.
        - ISO alpha-2 codes are used to generate the flag symbols.
        - Flag appearance depends on the emoji support of your device,
          browser, and operating system.

        **Note:** This directory focuses on countries, not dependent
        territories or disputed regional flags.
        """
    )
