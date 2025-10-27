# String Operation

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Performs a wide range of string and list manipulations based on a selected operation. It supports case-insensitive matching, optional reverse-from-end processing, and auxiliary parameters for fine control. Returns both the transformed output and an operation-specific result (such as success flags, counts, or indexes).

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltStringOperation.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node whenever you need to transform or analyze strings or lists in a workflow: joining/splitting text, searching for substrings, replacing content, generating repetitions, selecting random inputs, or formatting case. Select the desired operation, provide the main input (string or list), and use aux/param fields as needed (e.g., delimiters, search targets, counts, indexes). The second output typically indicates success, length, or index results depending on the operation.

## Inputs

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 15%;">
<col style="width: 10%;">
<col style="width: 15%;">
<col style="width: 30%;">
<col style="width: 30%;">
</colgroup>
<thead><tr><th>Field</th><th>Required</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">input</td><td>True</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Primary value to process. Can be a string or a list, depending on the chosen operation.</td><td style="word-wrap: break-word;">Hello world</td></tr>
<tr><td style="word-wrap: break-word;">operation</td><td>True</td><td style="word-wrap: break-word;">['COMPARE','CONCATENATE','COUNT','ENDS_WITH','EXTRACT_BETWEEN','FIND','GENERATE','GET_LINE','IS_ALPHA','IS_NUMERIC','JOIN','LENGTH','LOWERCASE','PROPERCASE','REPLACE','RANDOM_INPUT','RANDOM_ELEMENT','REVERSE','SLICE','SPLIT','SPLIT_LINES','STARTS_WITH','STRIP','TO_LIST','TO_STRING','TRIM_SPACES','UPPERCASE']</td><td style="word-wrap: break-word;">The action to perform. Each operation may interpret inputs differently (see notes for key behaviors).</td><td style="word-wrap: break-word;">REPLACE</td></tr>
<tr><td style="word-wrap: break-word;">start_from_end</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, operations that consider order/searching act from the end by internally reversing the input before processing. Some operations reset this internally.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">case_insensitive</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, applicable operations (e.g., FIND, STARTS_WITH, ENDS_WITH, REPLACE) ignore case.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">aux1</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Auxiliary input 1. Often used as the search term, delimiter, repetition count, or index depending on operation. Overridden by param1 if provided.</td><td style="word-wrap: break-word;">,</td></tr>
<tr><td style="word-wrap: break-word;">aux2</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Auxiliary input 2. Often used as a replacement string, second bound, step, or removal flag depending on operation. Overridden by param2 if provided.</td><td style="word-wrap: break-word;">-</td></tr>
<tr><td style="word-wrap: break-word;">aux3</td><td>False</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Auxiliary input 3. Often used as a count, end index, or limit depending on operation. Overridden by param3 if provided.</td><td style="word-wrap: break-word;">1</td></tr>
<tr><td style="word-wrap: break-word;">param1</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">String parameter alternative to aux1. If not empty, it replaces aux1.</td><td style="word-wrap: break-word;">world</td></tr>
<tr><td style="word-wrap: break-word;">param2</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">String parameter alternative to aux2. If not empty, it replaces aux2.</td><td style="word-wrap: break-word;">Earth</td></tr>
<tr><td style="word-wrap: break-word;">param3</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">String parameter alternative to aux3. If not empty, it replaces aux3.</td><td style="word-wrap: break-word;">3</td></tr>
</tbody>
</table>
</div>

## Outputs

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 20%;">
<col style="width: 20%;">
<col style="width: 35%;">
<col style="width: 25%;">
</colgroup>
<thead><tr><th>Field</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">output</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">The processed value (string or list) after applying the chosen operation.</td><td style="word-wrap: break-word;">Hello Earth</td></tr>
<tr><td style="word-wrap: break-word;">result</td><td style="word-wrap: break-word;">WILDCARD</td><td style="word-wrap: break-word;">Operation-specific result: may be True/False, length/count, index or list of indexes, or selected element.</td><td style="word-wrap: break-word;">True</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Operations expect specific input types: e.g., RANDOM_ELEMENT requires input to be a list; SPLIT and SPLIT_LINES require input to be a string and will throw an error if given a list.
- start_from_end reverses the input before processing and may be reset to false by some operations (e.g., RANDOM_INPUT, RANDOM_ELEMENT, CONCATENATE, JOIN, GENERATE, TO_LIST, IS_NUMERIC, IS_ALPHA, GET_LINE for lists, PROPERCASE for lists). If still true after processing, the node reverses the final output.
- case_insensitive affects supported operations only: STARTS_WITH, ENDS_WITH, FIND, and REPLACE (performed using case-insensitive regex substitution).
- REPLACE: aux1=target, aux2=replacement, aux3=count. A count of 0 is treated as unlimited. Works on strings and per-element of lists.
- FIND: Searches for aux1 within input. aux2 and aux3 (if provided) are start and end indexes. Returns index for string input, or a list of per-element indexes for list input. With start_from_end on strings, uses rfind.
- JOIN: Input must be a list of strings; aux1 is the delimiter (defaults to empty string). Returns True/False in result for success.
- GENERATE: aux1 must be a positive integer. Repeats input aux1 times. For strings, concatenates; for lists, extends. aux2 (string) is inserted between repetitions.
- GET_LINE: For strings, aux1 is 1-based line number; for lists, aux1 is 0-based index (or from end if start_from_end is true). aux1 must be positive for strings.
- COUNT uses Python's .count(): counts substring occurrences in strings or element occurrences in lists.
- TO_LIST converts strings to a list of characters; lists pass through unchanged. TO_STRING converts to string (input is already converted internally).
- SLICE: Uses Python slicing [aux1:aux2:aux3] on the (possibly reversed) input. aux values are converted to integers if provided. result returns length of the slice.
- STRIP trims characters specified by aux1 from both ends; TRIM_SPACES is STRIP with a space character. On lists, applies to each element. When case_insensitive is true, also strips lower and upper variants.
- PROPERCASE capitalizes the first character (string.capitalize). On lists, applies per-element.
- RANDOM_INPUT selects randomly among input, aux1, aux2, aux3 (non-None). RANDOM_ELEMENT selects a random element from the input list; if aux1 is truthy, it pops (removes) the element.
- LENGTH returns len(input). REVERSE reverses the string or the list.
- param1/param2/param3 override aux1/aux2/aux3 if provided (non-empty strings).

## Troubleshooting
- Error: 'The RANDOM_ELEMENT operation expects a List for Input!' — Provide a list as input when using RANDOM_ELEMENT.
- Error: 'The input cannot be a List for the SPLIT operation!' or 'SPLIT_LINES' — Use a string as input for SPLIT or SPLIT_LINES.
- Error: 'Input cannot be successfully converted to a string!' — Ensure the input can be converted to text (e.g., avoid unsupported types).
- GET_LINE returns False or empty output — For strings, ensure aux1 is a positive 1-based line number; for lists, ensure the index is within bounds.
- GENERATE fails — aux1 must be a positive integer. For lists, ensure elements and optional aux2 (if used) are compatible for concatenation.
- JOIN result is False — Ensure input is an iterable of strings and aux1 is a valid string delimiter.
- FIND returns -1 — The substring was not found or parameters are invalid; check aux1 (search term) and optional aux2/aux3 (start/end).
- REPLACE has no effect — Verify aux1 (target) and aux2 (replacement) are correct; if aux3 is 0, it is treated as unlimited replacements.
- Unexpected reversed output — Some operations honor start_from_end; if reversal is not desired, set start_from_end to false.
