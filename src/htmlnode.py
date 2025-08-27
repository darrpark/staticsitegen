class HTMLNode:


    # tag - a string representing the HTML tag name
    # value - a string representing the value of the HTML tag
    # children - a list of HTMLNode objects representing the children of this node
    # props - dictionary of key-value pairs representing the attributes of the HTML tag

    def __init__(self, tag=None, value=None, children=[], props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def  to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        html_prop = ""
        if self.props != None:
            for prop_key, prop_value in sorted(self.props.items()):
                html_prop += f' {prop_key}="{prop_value}"'
        return html_prop

    def __repr__(self):
        return f"Tag={self.tag}\nValue={self.value}\nChildren={self.children}\nProps={self.props}"


class LeafNode(HTMLNode):

    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, [], props)

    def to_html(self):
        if self.value == None:
            raise ValueError("LeafNode must have a value")
        if self.tag == None:
            return self.value
        if self.props == None:
            return f"<{self.tag}>{self.value}</{self.tag}>"
        else:
            html = f"<{self.tag}"
            html += self.props_to_html()
            html += f">{self.value}</{self.tag}>"
            return html


class ParentNode(HTMLNode):

    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag == None:
            raise ValueError("ParentNode must have a tag")
        if self.children == None:
            raise ValueError("ParentNode has no children")
        if self.children == []:
            raise ValueError("ParentNode's child value is missing")
        else:
            html_tag = f'<{self.tag}'
            html_tag += self.props_to_html()
            html_tag += f'>'
            for node in self.children:
                html_tag += node.to_html()
            return html_tag + f"</{self.tag}>"
