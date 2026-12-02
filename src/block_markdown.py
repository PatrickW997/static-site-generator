import re
from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import HTMLNode, ParentNode, LeafNode
from inline_markdown import text_to_textnodes
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown: str) -> list:
    split_markdown: list = markdown.split("\n\n")
    clean_list: list = []
    for element in split_markdown:
        if element.strip() != "":
            clean_list.append(element.strip())
    return clean_list


def block_to_block_type(md_text_block: str) -> BlockType:
    # check for HEADING
    if re.match("(#){1,6} .+", md_text_block):
        return BlockType.HEADING

    # check for CODE
    if md_text_block.startswith("```\n") and md_text_block.endswith("```"):
        return BlockType.CODE

    # check for QUOTE
    if all(map(lambda x : x.startswith(">"), md_text_block.split("\n"))):
        return BlockType.QUOTE
    # -alternative-
    #    md_text_block_lines = md_text_block.split("\n")
    #    is_quote = True
    #    for line in md_text_block_lines:
    #        if not line.startswith(">"):
    #            is_quote = False
    #            break
    #    if is_quote:
    #    return BlockType.QUOTE

    # check for UNORDERED_LIST
    if all(map(lambda x : x.startswith("- "), md_text_block.split("\n"))):
        return BlockType.UNORDERED_LIST

    # check for ORDERED_LIST
    if all(map(lambda x, y : x.startswith(f"{y}. "), md_text_block.split("\n"), range(1,len(md_text_block.splitlines())+1))):
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown: str) -> ParentNode:
    md_block_list = markdown_to_blocks(markdown)
    converted_markdown = []
    for block in md_block_list:
        block_blocktype = block_to_block_type(block)
        if block_blocktype == BlockType.PARAGRAPH:
            paragraph_text = block.replace("\n", " ")
            converted_markdown.append(ParentNode("p", text_to_children(paragraph_text)))

        if block_blocktype == BlockType.CODE:
            code_text = block[4:-3]
            code_text_node = TextNode(code_text, TextType.TEXT)
            html_code_node = text_node_to_html_node(code_text_node)
            converted_markdown.append(ParentNode("pre",[ParentNode("code", [html_code_node])]))

        if block_blocktype == BlockType.HEADING:
            heading_split = block.split(" ", 1)
            heading_tag = f"h{len(heading_split[0])}"
            converted_markdown.append(ParentNode(heading_tag, text_to_children(heading_split[1])))

        if block_blocktype == BlockType.QUOTE:
            pass

        if block_blocktype == BlockType.UNORDERED_LIST:
            pass

        if block_blocktype == BlockType.ORDERED_LIST:
            pass


    return ParentNode("div",converted_markdown)

def text_to_children(text_value : str) -> list[HTMLNode]: # helper function that will find children for above
    textnodes_list = text_to_textnodes(text_value)
    htmlnode_list = []
    for node in textnodes_list:
        htmlnode_list.append(text_node_to_html_node(node))
    return htmlnode_list
