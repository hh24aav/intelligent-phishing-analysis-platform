def format_scan_history(scans):

    rows = ""

    for scan in scans:

        rows += f"""

        <tr>

            <td>{scan[0]}</td>

            <td>{scan[1]}</td>

            <td>{scan[2]}</td>

            <td>{scan[3]}</td>

            <td>{scan[4]}</td>

        </tr>

        """

    return rows
